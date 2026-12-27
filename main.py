"""Fast optimal 15-puzzle solver: IDA* with Manhattan + linear-conflict heuristic.
Usage: python3 main.py "1 2 3 4 5 6 7 8 9 10 11 12 13 14 0 15"
Prints the optimal move sequence (blank moves: U/D/L/R) and its length.
"""
import sys

GOAL = tuple(range(1, 16)) + (0,)
ROW = [i // 4 for i in range(16)]
COL = [i % 4 for i in range(16)]
# Manhattan distance of tile t at position p
MD = [[0]*16 for _ in range(16)]
for t in range(1, 16):
    gr, gc = ROW[t-1], COL[t-1]
    for p in range(16):
        MD[t][p] = abs(ROW[p]-gr) + abs(COL[p]-gc)

def heuristic(board):
    h = sum(MD[t][p] for p, t in enumerate(board) if t)
    # linear conflicts: rows
    for r in range(4):
        tiles = [board[r*4+c] for c in range(4) if board[r*4+c] and ROW[board[r*4+c]-1] == r]
        for i in range(len(tiles)):
            for j in range(i+1, len(tiles)):
                if COL[tiles[i]-1] > COL[tiles[j]-1]:
                    h += 2
    # linear conflicts: columns
    for c in range(4):
        tiles = [board[r*4+c] for r in range(4) if board[r*4+c] and COL[board[r*4+c]-1] == c]
        for i in range(len(tiles)):
            for j in range(i+1, len(tiles)):
                if ROW[tiles[i]-1] > ROW[tiles[j]-1]:
                    h += 2
    return h

def solvable(board):
    tiles = [t for t in board if t]
    inv = sum(1 for i in range(len(tiles)) for j in range(i+1, len(tiles)) if tiles[i] > tiles[j])
    blank_row_from_bottom = 4 - ROW[board.index(0)]
    return (inv + blank_row_from_bottom) % 2 == 1

MOVES = [(-4, 'U'), (4, 'D'), (-1, 'L'), (1, 'R')]

def solve(board):
    if not solvable(board):
        return None
    board = list(board)
    blank = board.index(0)
    bound = heuristic(board)
    path = []
    while True:
        result = _search(board, blank, 0, bound, 0, path)
        if result is None:
            return ''.join(path)
        if result == float('inf'):
            return None
        bound = result

def _search(board, blank, g, bound, prev, path):
    f = g + heuristic(board)
    if f > bound:
        return f
    if tuple(board) == GOAL:
        return None
    nxt = float('inf')
    r, c = ROW[blank], COL[blank]
    for delta, name in MOVES:
        if delta == -prev:
            continue
        if delta == -4 and r == 0: continue
        if delta == 4 and r == 3: continue
        if delta == -1 and c == 0: continue
        if delta == 1 and c == 3: continue
        nb = blank + delta
        board[blank], board[nb] = board[nb], board[blank]
        path.append(name)
        t = _search(board, nb, g+1, bound, delta, path)
        if t is None:
            return None
        nxt = min(nxt, t)
        path.pop()
        board[blank], board[nb] = board[nb], board[blank]
    return nxt

if __name__ == '__main__':
    nums = [int(x) for x in ' '.join(sys.argv[1:]).replace(',', ' ').split()]
    assert sorted(nums) == list(range(16)), 'need a permutation of 0..15'
    sol = solve(tuple(nums))
    print('unsolvable' if sol is None else f'{sol} ({len(sol)} moves)')
