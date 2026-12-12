"""Sant Antoni '87 (33.11): the text for the f0 'THE JOB NOW' page, written
out as jobtext87.6502 for bank E's status87.  One block per mission step
(mstep 0-50), plus the opening: who it's for, the job's name, and up to four
lines of what to do.  Every line fits the page (19 characters)."""
W = 19
WHO = ['MARIANO', 'NEUS', 'XAVI', 'PEPITA', 'AN ERRAND', 'THE OPENING']
MAR, NEUS, XAVI, PEP, ERR, OPEN = range(6)
# mstep: (who, title, lines)
STEPS = {
    0: (MAR, "MARIANO'S FIRST JOB", ["GET A CAR - ANY", "WILL DO. PARKED", "ONES ARE EASIEST"]),
    1: (MAR, "MARIANO'S FIRST JOB", ["PICK UP MARIANO AT", "HIS BAR IN THE", "WEST END"]),
    2: (MAR, "MARIANO'S FIRST JOB", ["DRIVE HIM TO THE", "GANG'S FINCA, UP", "THE TRACK NORTH.", "LOSE ANY POLICE"]),
    3: (NEUS, "THE BOAT RUN", ["TAKE A BOAT FROM", "THE PIER"]),
    4: (NEUS, "THE BOAT RUN", ["OUT TO THE DROP AT", "SEA. STOP BESIDE", "THE PACKAGES"]),
    5: (NEUS, "THE BOAT RUN", ["THE PACKAGES BACK", "TO NEUS AT THE END", "OF THE PIER"]),
    6: (MAR, "YOU RAN HIM OVER!", ["FETCH MARIANO FROM", "THE CENTRE DE SALUT"]),
    7: (MAR, "YOU RAN HIM OVER!", ["TAKE MARIANO HOME", "TO HIS BAR"]),
    8: (ERR, "FETCH IT", ["THE ARROW SHOWS", "WHERE IT IS. AT SEA", "STOP BESIDE IT IN", "A BOAT"]),
    9: (ERR, "TAKE IT BACK", ["ON FOOT, TO WHOEVER", "GAVE YOU THE JOB"]),
    10: (MAR, "MARIANO'S FIRST JOB", ["WAIT: HE'S GETTING", "IN YOUR CAR"]),
    11: (MAR, "MARIANO'S FIRST JOB", ["WAIT: HE'S GETTING", "OUT AT THE FINCA"]),
    12: (MAR, "THE DOOR", ["3 TROUBLEMAKERS", "OUTSIDE A BAR. ALL", "DOWN IN A MINUTE,", "BEFORE THE POLICE"]),
    13: (MAR, "THE FLYERS", ["7 DROPS ON A", "MOTORBIKE: RIDE ON", "TO EACH SQUARE,", "THEN BACK TO HIM"]),
    14: (MAR, "THE RIVAL BAR", ["CROWBAR IN HAND", "(F1-F6), ON FOOT.", "SMASH ITS TILL"]),
    15: (MAR, "THE RIVAL BAR", ["THE TAKINGS BACK", "TO MARIANO, ON FOOT"]),
    16: (MAR, "HIS MERC", ["THEY LIFTED IT.", "IT'S OUT BY THE", "FACTORY, LOCKED"]),
    17: (MAR, "HIS MERC", ["BACK TO MARIANO", "WITH NO STARS ON", "YOU AND BARELY A", "SCRATCH"]),
    18: (NEUS, "FRESH FISH", ["A CRATE FROM TIO", "VICENT'S FISH QUAY"]),
    19: (NEUS, "FRESH FISH", ["THE CRATE TO THE", "MERCAT IN TIME.", "NO KNOCKS!"]),
    20: (NEUS, "NIGHT LANDING", ["THE PACKAGES AT", "CALA GRACIO, UP", "THE WEST COAST"]),
    21: (NEUS, "NIGHT LANDING", ["THE PACKAGES TO", "MARIANO'S BAR,", "PAST THE PATROLS"]),
    22: (NEUS, "THE CUSTOMS MAN", ["TAKE THE GUARDIA'S", "CAR AT THE FERRY"]),
    23: (NEUS, "THE CUSTOMS MAN", ["HIS CAR INTO THE", "CRUSHER AT THE", "SCRAPYARD"]),
    24: (NEUS, "THE BOAT", ["A BOAT FROM THE", "PRIVATE MARINA"]),
    25: (NEUS, "THE BOAT", ["OUT PAST THE PIER", "TO MEET THE SHIP"]),
    26: (NEUS, "THE BOAT", ["THE STOCK BACK TO", "THE MARINA BEFORE", "THE PATROL BOAT"]),
    27: (PEP, "THE OLD BUS", ["MEET PEPITA AT HER", "FINCA'S YARD GATE,", "UP NORTH"]),
    28: (PEP, "THE OLD BUS", ["5 PARTS TO FIX IT.", "THE ARROW SHOWS THE", "NEAREST. TAKE THEM", "TO THE BUS"]),
    29: (PEP, "THE OLD BUS", ["THE OKUPAS GET ON", "THE BUS, THEN YOU"]),
    30: (PEP, "THE OLD BUS", ["DRIVE THE BUS TO", "THE IBIZA ROAD AT", "THE EAST EDGE.", "PEPE'S AFTER YOU!"]),
    31: (XAVI, "THE DJ", ["FETCH THE DJ FROM", "THE IBIZA ROAD,", "EDGE OF TOWN"]),
    32: (XAVI, "THE DJ", ["THE DJ TO ES", "PARAISO BEFORE THE", "DOORS OPEN"]),
    33: (XAVI, "THE RACE", ["A BET: IN A CAR,", "ROUND THE TOWN'S", "4 CORNERS"]),
    34: (XAVI, "THE RACE", ["THE CHECKPOINTS IN", "TURN, THEN BACK TO", "ES PARAISO'S DOOR"]),
    35: (XAVI, "THE GUEST", ["PICK UP LAURENT'S", "GUEST AT A VILLA", "OUT WEST"]),
    36: (XAVI, "THE GUEST", ["THE GUEST TO", "GLORY'S WITHOUT", "A SCRATCH"]),
    37: (XAVI, "THE COP CAR", ["A POLICE CAR IN A", "LOCK-UP, LOCKED"]),
    38: (XAVI, "THE COP CAR", ["TO XAVI'S DOOR.", "DON'T RESPRAY IT"]),
    39: (XAVI, "THE TAKINGS", ["THE NIGHT'S CASH", "FROM XAVI (A FREE", "POCKET)"]),
    40: (XAVI, "THE TAKINGS", ["THE CASH TO THE", "BANK IN A MINUTE.", "THE POLICE KNOW!"]),
    41: (XAVI, "THE LEDGER", ["GLORY'S BOOKS: ON", "FOOT TO ITS DOOR"]),
    42: (XAVI, "THE LEDGER", ["CRACK THE SAFE:", "SPACE ON THE MARK"]),
    43: (XAVI, "THE LEDGER", ["THE BOOKS BACK", "TO XAVI"]),
    44: (XAVI, "TAKEOVER NIGHT", ["TO GLORY'S DOOR.", "ALL BEFORE DAWN"]),
    45: (XAVI, "TAKEOVER NIGHT", ["FETCH MONSIEUR", "LAURENT AT THE", "VILLA"]),
    46: (XAVI, "TAKEOVER NIGHT", ["LAURENT TO GLORY'S", "IN A CAR"]),
    47: (XAVI, "TAKEOVER NIGHT", ["FETCH THE DJ"]),
    48: (XAVI, "TAKEOVER NIGHT", ["THE DJ TO GLORY'S", "IN A CAR"]),
    49: (XAVI, "THE GETAWAY", ["THE BOAT'S AT CALA", "SALADA, UP NORTH.", "GET ON IT"]),
    50: (XAVI, "THE GETAWAY", ["OUT TO SEA:", "HEAD NORTH"]),
}
OPENING = (OPEN, "FIRST, A SALE", ["SELL THE BAG TO", "MARIANO AT HIS BAR", "IN THE WEST END,", "ON FOOT"])
# phone jobs, by type: name, and what to do
JOBS = [("CAR THEFT", ["STOP ON THE SPOT", "WITH NO DAMAGE"]),
        ("NARCOTICS", ["PICK IT UP, THEN", "DELIVER IT"]),
        ("GETAWAY", ["PICK THEM UP, THEN", "DROP THEM OFF"]),
        ("HOT CAR", ["RESPRAY IT AT A", "GARAGE FIRST"]),
        ("CREW JOB", ["THE CREW, THE JOB,", "THEN THE HIDEOUT"]),
        ("TOW OR HAUL", ["T HOOKS IT UP. TAKE", "IT WHERE IT'S GOING"]),
        ("TAXI FARE", ["TAKE THEM WHERE", "THEY'RE GOING"]),
        ("AMBULANCE", ["TO THE CENTRE DE", "SALUT, QUICKLY"])]

def s(t):
    assert len(t) <= W, (t, len(t)); assert '"' not in t
    return 'EQUS "%s", 0' % t
L = ['\\ made by mkjobpage.py (33.11): the f0 page THE JOB NOW', 'NJPSTEP = %d' % (max(STEPS) + 1)]
for k in sorted(STEPS) + ['open']:
    who, title, lines = STEPS[k] if k != 'open' else OPENING
    assert len(lines) <= 4
    L.append('.jp_%s EQUB %d : %s' % (k, who, s(title)))
    for ln in lines: L.append('    ' + s(ln))
    L.append('    EQUB 0')
L.append('.jptl EQUB ' + ', '.join('LO(jp_%d)' % k for k in range(max(STEPS) + 1)))
L.append('.jpth EQUB ' + ', '.join('HI(jp_%d)' % k for k in range(max(STEPS) + 1)))
L.append('.jpwho EQUW ' + ', '.join('jpw_%d' % i for i in range(len(WHO))))
for i, w in enumerate(WHO): L.append('.jpw_%d %s' % (i, s(('FOR ' + w) if i < 4 else w)))
L.append('.jpjob EQUW ' + ', '.join('jpj_%d' % i for i in range(len(JOBS))))
for i, (n, lines) in enumerate(JOBS):
    L.append('.jpj_%d %s' % (i, s(n)))
    for ln in lines: L.append('    ' + s(ln))
    L.append('    EQUB 0')
open('jobtext87.6502', 'w').write('\n'.join(L) + '\n')
print('jobtext87.6502:', len(STEPS), 'steps')
