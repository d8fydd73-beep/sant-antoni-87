"""Write BBC Micro cassette files into a UEF tape image (uncompressed)."""
import struct

def crc16(data):
    crc = 0
    for b in data:
        crc ^= b << 8
        for _ in range(8):
            crc = ((crc << 1) ^ 0x1021) & 0xFFFF if crc & 0x8000 else (crc << 1) & 0xFFFF
    return crc

def chunk(cid, payload):
    return struct.pack('<HI', cid, len(payload)) + payload

def tone(cycles):
    return chunk(0x0110, struct.pack('<H', cycles))

def gap(units):
    return chunk(0x0112, struct.pack('<H', units))

def file_blocks(name, data, load, exe):
    out = b''
    nblocks = max(1, (len(data) + 255) // 256)
    for n in range(nblocks):
        part = data[n * 256:(n + 1) * 256]
        flag = 0x80 if n == nblocks - 1 else 0
        if len(part) == 0:
            flag |= 0x40
        hdr = name.encode('ascii') + b'\0'
        hdr += struct.pack('<IIHHBI', load, exe, n, len(part), flag, 0)
        blk = b'\x2a' + hdr + struct.pack('>H', crc16(hdr))
        if part:
            blk += part + struct.pack('>H', crc16(part))
        out += tone(4800 if n == 0 else 1200) + chunk(0x0100, blk)
    return out

def make_uef(files):
    """files: list of (name, data, load, exec). Addresses as 16-bit; I/O
    processor (high word &FFFF) is added."""
    body = b''
    for i, (name, data, load, exe) in enumerate(files):
        if i:
            body += gap(2400)  # ~1 s of silence between files
        body += file_blocks(name, bytes(data), 0xFFFF0000 | load, 0xFFFF0000 | exe)
    body += tone(7200) + gap(2400)      # 3 s of tone and 1 s of silence at the end
    return b'UEF File!\0' + bytes([10, 0]) + body

def basic_line(num, text):
    """Tokenise a very small subset: the caller passes already-tokenised bytes."""
    return bytes([0x0D, num >> 8, num & 255, len(text) + 4]) + text

TOK = {'REM': 0xF4, 'MODE': 0xEB, 'PRINT': 0xF1, 'VDU': 0xEF, 'CALL': 0xD6}

def loader(name, title):
    prog = b''
    prog += basic_line(10, bytes([TOK['REM']]) + (' ' + title).encode())
    prog += basic_line(20, ('*RUN ' + name).encode())
    prog += b'\x0D\xFF'
    return prog
