# Test Maze Layouts

SMALL_LAYOUT = [
    '#####',
    '#...#',
    '#####'
]

VALID_LAYOUT = [
    '#######',
    '#.#...#',
    '#.#.#.#',
    '#.....#',
    '#.....#',
    '#######'
]

SEALED_LAYOUT = [ # Smaller Impossible Layout
    '#####',
    '#.#.#',
    '#####'
]

IMPOSSIBLE_LAYOUT = [ # Pellets At (3, 3), (4, 2) Cannot Be Reached
    '######',
    '#...##',
    '#.##.#',
    '#.#.##',
    '######',
]