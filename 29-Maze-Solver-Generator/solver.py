import time
from mazag import generate_maze

maze = generate_maze()
SIZE = len(maze)

visited = set()

def print_maze():
    for row in maze:
        line = ""
        for cell in row:
            if cell == 1:
                line += "█ "
            elif cell == 2:
                line += "* "
            else:
                line += "  "
        print(line)
    print("\n")


def solve(x, y):

    if x < 0 or y < 0 or x >= SIZE or y >= SIZE:
        return False

    if maze[x][y] != 0 or (x,y) in visited:
        return False

    visited.add((x,y))
    maze[x][y] = 2

    print_maze()
    time.sleep(0.1)

    if (x,y) == (SIZE-1, SIZE-1):
        print("Maze solved!")
        return True

    if solve(x+1,y): return True
    if solve(x-1,y): return True
    if solve(x,y+1): return True
    if solve(x,y-1): return True

    maze[x][y] = 0
    return False


print("Generated Maze:")
print_maze()

solve(0,0)