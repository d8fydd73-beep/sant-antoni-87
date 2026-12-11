exec(open('test.py').read().split("hold(80)")[0])
hold(80)
ml = S['main']
marks = []; work = []
orig = b.step
def step(op):
    if b.pc == ml + 3: marks.append(b.cycles)
    if b.pc == ml and marks: work.append(b.cycles - marks[-1])
    orig(op)
b.step = step
for k in ['X', '/', 'Z', ':', 'X', '/', 'Z', ':']:
    hold(60, k)
print('frames', len(work), 'work per frame: max', max(work), 'avg', sum(work) // len(work), 'over 80000:', sum(w > 80000 for w in work))
