# Fonte pixelada pequena (maiúsculas 5 linhas, minúsculas 4 + ascendente/descendente) no estilo das citações do esgoto.
# Linhas: 0-1 acentos, 2 = topo das maiúsculas/ascendentes, 3-6 = altura-x, 7-8 = descendentes.
import numpy as np
def _g(*linhas, topo=2):
    w = max(len(l) for l in linhas); m = np.zeros((9, w), bool)
    for k, l in enumerate(linhas):
        for x, c in enumerate(l):
            if c == 'X': m[topo + k, x] = True
    return m
F = {
 'O': _g('.XX.', 'X..X', 'X..X', 'X..X', '.XX.'),
 'U': _g('X..X', 'X..X', 'X..X', 'X..X', '.XX.'),
 'E': _g('XXXX', 'X...', 'XXX.', 'X...', 'XXXX'),
 'Q': _g('.XX.', 'X..X', 'X..X', 'X.X.', '.X.X'),
 'm': _g('XX.X.', 'X.X.X', 'X.X.X', 'X.X.X', topo=3),
 'e': _g('.XX.', 'XXXX', 'X...', '.XXX', topo=3),
 'l': _g('X.', 'X.', 'X.', 'X.', '.X'),
 'h': _g('X...', 'XXX.', 'X..X', 'X..X', 'X..X'),
 'o': _g('.XX.', 'X..X', 'X..X', '.XX.', topo=3),
 'r': _g('X.XX', 'XX..', 'X...', 'X...', topo=3),
 'd': _g('...X', '.XXX', 'X..X', 'X..X', '.XXX'),
 'a': _g('XXX.', '.XXX', 'X..X', '.XXX', topo=3),
 'ã': _g('.X.X', 'X.X.', '....', 'XXX.', '.XXX', 'X..X', '.XXX', topo=0),
 'i': _g('X', '.', 'X', 'X', 'X'),
 't': _g('X..', 'XXX', 'X..', 'X..', '.XX'),
 'u': _g('X..X', 'X..X', 'X..X', '.XXX', topo=3),
 'q': _g('.XXX', 'X..X', 'X..X', '.XXX', '...X', '...X', topo=3),
 '.': _g('X', topo=6),
 '"': _g('X.X', 'X.X'),
}
def linha(txt, esp=2, gap=1):
    cols = []
    for k, ch in enumerate(txt):
        if ch == ' ': cols.append(np.zeros((9, esp), bool)); continue
        cols.append(F[ch])
        if k < len(txt) - 1: cols.append(np.zeros((9, gap), bool))
    return np.concatenate(cols, 1)
