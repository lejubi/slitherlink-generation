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

    while len(adj) != 0:
        randCell = random.choice(adj)
        adj.remove(randCell)

        adj_zero = 0;
        adj_one = 0;

        # counting adjacencies

        if randCell[0] + 1 < size:
            if grid[randCell[0]+1][randCell[1]] == "1":
                adj_one += 1
            else:
                adj_zero += 1
        if randCell[1] + 1 < size:
            if grid[randCell[0]][randCell[1]+1] == "1":
                adj_one += 1
            else:
                adj_zero += 1
        if randCell[0] - 1 >= 0:
            if grid[randCell[0]-1][randCell[1]] == "1":
                adj_one += 1
            else:
                adj_zero += 1
        if randCell[1] - 1 >= 0:
            if grid[randCell[0]][randCell[1]-1] == "1": 
                adj_one += 1
            else:
                adj_zero += 1

        # counting diagonals

        dia_zero = 0;
        dia_one = 0;

        if randCell[0] + 1 < size and randCell[1] + 1 < size:
            if grid[randCell[0]+1][randCell[1]+1] == "1":
                dia_one += 1
            else:
                dia_zero += 1
        if randCell[0] + 1 < size and randCell[1] - 1 >= 0:
            if grid[randCell[0]+1][randCell[1]-1] == "1":
                dia_one += 1
            else:
                dia_zero += 1
        if randCell[0] - 1 >= 0 and randCell[1] + 1 < size:
            if grid[randCell[0]-1][randCell[1]+1] == "1":
                dia_one += 1
            else:
                dia_zero += 1
        if randCell[0] - 1 >= 0 and randCell[1] - 1 >= 0:
            if grid[randCell[0]-1][randCell[1]-1] == "1":
                dia_one += 1
            else:
                dia_zero += 1

        # connectivity check
        adj_count = adj_zero + adj_one
        flips = count_flips(grid, randCell)

        if flips <= 2 * adj_count - 4:
            if adj_zero == adj_one:
                if dia_one == 3:
                    grid[randCell[0]][randCell[1]] = "1"
                    add_adjacent_cells(grid, randCell, size, adj)
                    print("---")
                    print_grid(grid)

            elif adj_zero > adj_one:
                # don't flip to 1 if a diagonal neighbour is 1 and
                # the two orthogonal cells between them are both 0
                grid[randCell[0]][randCell[1]] = "1"
                add_adjacent_cells(grid, randCell, size, adj)
                print("---")
                print_grid(grid)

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

def count_flips(grid, cell):
    # Collect existing neighbors in clockwise order starting at (1,0)
    neighbor_offsets = [(1,0), (1,1), (0,1), (-1,1), (-1,0), (-1,-1), (0,-1), (1,-1)]
    values = []
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0

    for dx, dy in neighbor_offsets:
        nx = cell[0] + dx
        ny = cell[1] + dy
        if 0 <= nx < rows and 0 <= ny < cols:
            values.append(grid[nx][ny])

    if not values:
        return 0

    flips = 0
    # count transitions between consecutive neighbors, including wrap-around
    for i in range(len(values)):
        if values[i] != values[(i + 1) % len(values)]:
            flips += 1

    return flips

grid = generate_slitherlink(6)
print_grid(grid)