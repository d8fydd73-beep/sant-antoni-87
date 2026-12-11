"""Build, and turn any out-of-range branch into a branch round a JMP. Loops."""
import subprocess, re, sys
INV = {'BEQ':'BNE','BNE':'BEQ','BCC':'BCS','BCS':'BCC','BMI':'BPL','BPL':'BMI','BVC':'BVS','BVS':'BVC'}
for it in range(40):
    p = subprocess.run(['python3', 'build87.py'], capture_output=True, text=True)
    out = p.stdout + p.stderr
    m = re.findall(r'(\w+\.6502):(\d+): branch out of range', out)
    if not m:
        print(out.strip().splitlines()[-3:] if p.returncode else 'built'); sys.exit(p.returncode)
    f, n = m[-1]; n = int(n)
    L = open(f).read().split('\n')
    line = L[n - 1]
    def rep(mo):
        op, lab = mo.group(1), mo.group(2)
        return '%s P%%+5 : JMP %s' % (INV[op], lab)
    new = re.sub(r'\b(BEQ|BNE|BCC|BCS|BMI|BPL|BVC|BVS) +([A-Za-z_]\w*)', rep, line)
    print('%s:%d: %s' % (f, n, new.strip()))
    L[n - 1] = new
    open(f, 'w').write('\n'.join(L))
