"""Which pieces make up the Kettle fire, and where each one goes. build.py reads this.

The places were worked out from the Hero shapes, so that the pole rests in both forks and the handle rests on the pole. If you change a piece, move the others to suit.
"""
NAME = 'Kettle fire'

# name: (repository, file, ready-made piece, where in metres, turn in radians, size)
PIECES = {
    'stake 1': ('forked-stake', 'Forked stake', 'Forked stake 950 A', (.68, 0, 0), (0, .03, 1.5708), 1),
    'stake 2': ('forked-stake', 'Forked stake', 'Forked stake 950 B', (-.68, 0, 0), (.02, -.03, -1.5708), 1),
    'pole': ('log', 'Log', 'Pole 2400', (-.0002, .0279, .6873), (0, .0036, .0031), .72),
    'kettle': ('camp-kettle', 'Camp kettle', 'Camp kettle 180', (.03, .0282, .3751), (0, 0, 1.6908), 1),
}

# the material for each slot of each repository's pieces
MATERIALS = {
    'forked-stake': {'Bark': 'Oak bark', 'Wood': 'Oak', 'End grain': 'Oak end grain'},
    'log': {'Bark': 'Oak bark', 'Wood': 'Oak', 'End grain': 'Oak end grain'},
    'camp-kettle': {'Metal': 'Tinned iron', 'Handle metal': 'Forged iron'},
}
