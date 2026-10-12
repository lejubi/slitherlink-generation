import random

def generate_slitherlink(size):
    # blank grid
    grid = [["0"] * size for i in range(size)]
    adj = []

    # starting point
    randX = random.randint(1, size - 2)
    randY = random.randint(1, size - 2)
    grid[randX][randY] = "1"

    # list of adjacent cells to the starting point
    add_adjacent_cells(grid, (randX, randY), size, adj)

    while len(adj) != 0:

        randAdj = adj[random.randint(0, len(adj) - 1)]
        randAdjX = randAdj[0]
        randAdjY = randAdj[1]

        if (sameO(randAdjX, randAdjY, grid) > diffO(randAdjX, randAdjY, grid)) or (sameO(randAdjX, randAdjY, grid) == diffO(randAdjX, randAdjY, grid) and sameD(randAdjX, randAdjY, grid) > diffD(randAdjX, randAdjY, grid)):
            if (flips(randAdjX, randAdjY, grid) < 4):
                grid[randAdjX][randAdjY] = "1"
                adj.remove((randAdjX, randAdjY))
                add_adjacent_cells(grid, (randAdjX, randAdjY), size, adj)
                print_grid(grid);
            else:
                adj.remove((randAdjX, randAdjY))
        else:
            adj.remove((randAdjX, randAdjY))
    return grid

def print_grid(grid):
    for row in grid:
        print(" ".join(row))
    print()

def numO(x, y, grid):
    count = 0
    if x + 1 < len(grid) and y + 1 < len(grid):
        count += 1
    if x + 1 < len(grid) and y - 1 < len(grid):
        count += 1
    if x - 1 >= 0 and y + 1 < len(grid):
        count += 1
    if y - 1 >= 0 and x + 1 < len(grid):
        count += 1
    return count

def add_adjacent_cells(grid, randCell, size, adj):
    if randCell[0] + 1 < size - 1:
        if (randCell[0]+1, randCell[1]) not in adj and grid[randCell[0]+1][randCell[1]] == "0":
            adj.append((randCell[0]+1, randCell[1]))
    if randCell[1] + 1 < size - 1:
        if (randCell[0], randCell[1]+1) not in adj and grid[randCell[0]][randCell[1]+1] == "0":
            adj.append((randCell[0], randCell[1]+1))
    if randCell[0] - 1 >= 1:
        if (randCell[0]-1, randCell[1]) not in adj and grid[randCell[0]-1][randCell[1]] == "0":
            adj.append((randCell[0]-1, randCell[1]))
    if randCell[1] - 1 >= 1:
        if (randCell[0], randCell[1]-1) not in adj and grid[randCell[0]][randCell[1]-1] == "0":
            adj.append((randCell[0], randCell[1]-1))

def flips(x, y, grid):
    offsets = [
      (-1, -1),
      (-1, 0),
      (-1, 1),
      (0, 1),
      (1, 1),
      (1, 0),
      (1, -1),
      (0, -1),
  ]

    colors = []
    for dx, dy in offsets:
        nx, ny = x + dx, y + dy
        if 0 <= nx < len(grid) and 0 <= ny < len(grid):
            colors.append(grid[nx][ny])

    if not colors:
        return 0

    # Count color changes between consecutive neighbors in the ring
    flip_count = 0
    n = len(colors)
    for i in range(n):
        if colors[i] != colors[(i + 1) % n]:
            flip_count += 1

    return flip_count

def sameO(x, y, grid):
    same = 0
    if x + 1 < len(grid):
        if grid[x+1][y] == "0":
            same += 1
    if y + 1 < len(grid):
        if grid[x][y+1] == "0":
            same += 1
    if x - 1 >= 0:
        if grid[x-1][y] == "0":
            same += 1
    if y - 1 >= 0:
        if grid[x][y-1] == "0":
            same += 1
    return same

def diffO(x, y, grid):
    diff = 0
    if x + 1 < len(grid):
        if grid[x+1][y] == "1":
            diff += 1
    if y + 1 < len(grid):
        if grid[x][y+1] == "1":
            diff += 1
    if x - 1 >= 0:
        if grid[x-1][y] == "1":
            diff += 1
    if y - 1 >= 0:
        if grid[x][y-1] == "1":
            diff += 1
    return diff

def sameD(x, y, grid):
    same = 0
    if x + 1 < len(grid) and y + 1 < len(grid):
        if grid[x+1][y+1] == "0":
            same += 1
    if x + 1 < len(grid) and y - 1 >= 0:
        if grid[x+1][y-1] == "0":
            same += 1
    if x - 1 >= 0 and y + 1 < len(grid):
        if grid[x-1][y+1] == "0":
            same += 1
    if x - 1 >= 0 and y - 1 >= 0:
        if grid[x-1][y-1] == "0":
            same += 1
    return same

def diffD(x, y, grid):
    diff = 0
    if x + 1 < len(grid) and y + 1 < len(grid):
        if grid[x+1][y+1] == "1":
            diff += 1
    if x + 1 < len(grid) and y - 1 >= 0:
        if grid[x+1][y-1] == "1":
            diff += 1
    if x - 1 >= 0 and y + 1 < len(grid):
        if grid[x-1][y+1] == "1":
            diff += 1
    if x - 1 >= 0 and y - 1 >= 0:
        if grid[x-1][y-1] == "1":
            diff += 1
    return diff

grid = generate_slitherlink(8)
print_grid(grid)