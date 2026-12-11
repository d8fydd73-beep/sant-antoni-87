"""Vice87's map (from Getaway City's, with most of the river built over):
tile(x, y) as the game's gettile gives it (before the squares laid over it)."""
GRID = """HHPHHOOCOHHP
HCHHOOOOCHPH
PHHOSCOOOHHH
HHOOCOOOCXHP
WWLOYPJHLCWW
RRCRROOHHPHH
RCRRROCOHHCH
RRRCROOOPHHH
WWRRRCOHHHPH""".split()
T_LOCKUP, T_SCRAP, T_PRISON, T_LOCKDOOR, T_CRUSHER, T_HOSP = 18, 19, 20, 21, 22, 23
INNER = {'O': 9, 'H': 10, 'R': 11, 'C': 12, 'S': 13, 'L': T_LOCKUP, 'Y': T_SCRAP, 'J': T_PRISON, 'X': T_HOSP}
def tile(X, Y):
    if not (0 <= X < 80 and 0 <= Y < 60): return 9
    m, b, n, c = X % 7, X // 7, Y % 7, Y // 7
    if m < 2 and n < 2: return 0
    if m < 2: return 1 + m
    if n < 2: return 3 + n
    T = GRID[c][b]; ring = m in (2, 6) or n in (2, 6)
    if T == 'W': return 8
    if T == 'P': return 7 if (not ring and m + n in (6, 9)) else 6
    if ring: return 5
    return INNER[T]
