import random

def generate_slitherlink(size):
    # blank grid
    grid = [["0"] * size for i in range(size)]
    adj = []

    # starting point
    randX = random.randint(0, size - 1)
    randY = random.randint(0, size - 1)
    grid[randX][randY] = "1"

    # list of adjacent cells to the starting point
    add_adjacent_cells(grid, (randX, randY), size, adj)

    while True:
        if (sameO(randX, randY, grid) > diffO(randX, randY, grid)) or (sameO(randX, randY, grid) == diffO(randX, randY, grid) and sameD(randX, randY, grid) > diffD(randX, randY, grid)):
            if (flips(randX, randY, grid) > 2 * numO(randX, randY, grid) - 4):
                grid[randX][randY] = "1"
    
    return grid

def print_grid(grid):
    for row in grid:
        print(" ".join(row))

def add_adjacent_cells(grid, randCell, size, adj):
    if randCell[0] + 1 < size:
        if (randCell[0]+1, randCell[1]) not in adj and grid[randCell[0]+1][randCell[1]] == "0":
            adj.append((randCell[0]+1, randCell[1]))
    if randCell[1] + 1 < size:
        if (randCell[0], randCell[1]+1) not in adj and grid[randCell[0]][randCell[1]+1] == "0":
            adj.append((randCell[0], randCell[1]+1))
    if randCell[0] - 1 >= 0:
        if (randCell[0]-1, randCell[1]) not in adj and grid[randCell[0]-1][randCell[1]] == "0":
            adj.append((randCell[0]-1, randCell[1]))
    if randCell[1] - 1 >= 0:
        if (randCell[0], randCell[1]-1) not in adj and grid[randCell[0]][randCell[1]-1] == "0":
            adj.append((randCell[0], randCell[1]-1))

def flips(grid, cell):
    return

def sameO(x, y, grid):
    return

def diffO(x, y, grid):
    return

def sameD(x, y, grid):
    return 

def diffD(x, y, grid):
    return

grid = generate_slitherlink(6)
print_grid(grid)