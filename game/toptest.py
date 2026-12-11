exec(open('test.py').read().split("hold(80)")[0])
hold(80)
m[S['pxh']] = 30; m[S['pyh']] = 21 + 2; m[S['ph']] = 12; m[S['ps']] = 0
worst = 999
for i in range(150):
    hold(2, ':')
    cl = v('ncll') + 256 * v('nclh')
    cary = v('pyl') // 16 + v('pyh') * 16
    line = 40 + cary - cl          # TV line of the car's middle
    worst = min(worst, line)
print('car tile y', v('pyh') - 2, 'heading', v('ph'), 'camera line', cl, 'car on TV line', line, 'highest', worst, 'drawn', v('drawn'))
b.screenshot('top.png')
