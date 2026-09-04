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

    wiggle = False;

    while wiggle == False:
        randCell = random.choice(adj)

        adj_zero = 0;
        adj_one = 0;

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


        if adj_zero == adj_one:
            if dia_one > dia_zero:
                grid[randCell[0]][randCell[1]] = "1"
                add_adjacent_cells(grid, randCell, size, adj)
                print("---")
                print_grid(grid)

        elif adj_zero > adj_one:
            # don't flip to 1 if a diagonal neighbour is 1 and
            # the two orthogonal cells between them are both 0
            if not diagonal_blocked(grid, randCell[0], randCell[1], size):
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
        if (randCell[0]+1, randCell[1]) not in adj:
            adj.append((randCell[0]+1, randCell[1]))
    if randCell[1] + 1 < size:
        if (randCell[0], randCell[1]+1) not in adj:
            adj.append((randCell[0], randCell[1]+1))
    if randCell[0] - 1 >= 0:
        if (randCell[0]-1, randCell[1]) not in adj:
            adj.append((randCell[0]-1, randCell[1]))
    if randCell[1] - 1 >= 0:
        if (randCell[0], randCell[1]-1) not in adj:
            adj.append((randCell[0], randCell[1]-1))

def diagonal_blocked(grid, x, y, size):
    # Check four diagonal directions. For each diagonal cell that is 1,
    # ensure the two orthogonal neighbours between current cell and diagonal
    # are not both 0. If any diagonal is 1 and its two shared neighbours
    # are 0, block flipping this cell to 1.
    dirs = [ (1,1), (1,-1), (-1,1), (-1,-1) ]

    for dx, dy in dirs:
        dx1 = x + dx
        dy1 = y + dy
        if 0 <= dx1 < size and 0 <= dy1 < size:
            if grid[dx1][dy1] == "1":
                # orthogonal neighbours between (x,y) and (dx1,dy1)
                n1 = (x + dx, y)
                n2 = (x, y + dy)
                n1x, n1y = n1
                n2x, n2y = n2
                # ensure neighbours are inside grid
                ok1 = 0 <= n1x < size and 0 <= n1y < size
                ok2 = 0 <= n2x < size and 0 <= n2y < size
                if ok1 and ok2:
                    if grid[n1x][n1y] == "0" and grid[n2x][n2y] == "0":
                        return True
    return False

grid = generate_slitherlink(10)
print_grid(grid)