import numpy as np
import random

SIZE = 2

def generate_maze():
    maze = np.ones((SIZE, SIZE))

    def carve(x, y):
        maze[x][y] = 0
        directions = [(2,0),(-2,0),(0,2),(0,-2)]
        random.shuffle(directions)

        for dx, dy in directions:
            nx, ny = x + dx, y + dy

            if 0 <= nx < SIZE and 0 <= ny < SIZE and maze[nx][ny] == 1:
                maze[x + dx//2][y + dy//2] = 0
                carve(nx, ny)

    carve(0,0)

    maze[SIZE-1][SIZE-1] = 0
    return maze


if __name__ == "__main__":
    maze = generate_maze()
    print("Generated Maze:")
    print(maze)