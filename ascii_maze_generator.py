"""ASCII Maze Generator - generate (and optionally solve) mazes in ASCII."""
import argparse, random, sys

def generate(width, height, seed=None):
    rng = random.Random(seed)
    # cells: walls as a grid of (2h+1) x (2w+1); start fully walled
    rows, cols = 2 * height + 1, 2 * width + 1
    grid = [["#"] * cols for _ in range(rows)]
    stack = [(0, 0)]
    visited = {(0, 0)}
    grid[1][1] = " "
    while stack:
        cx, cy = stack[-1]
        neighbours = []
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < width and 0 <= ny < height and (nx, ny) not in visited:
                neighbours.append((nx, ny, dx, dy))
        if not neighbours:
            stack.pop()
            continue
        nx, ny, dx, dy = rng.choice(neighbours)
        grid[1 + 2 * cy + dy][1 + 2 * cx + dx] = " "
        grid[1 + 2 * ny][1 + 2 * nx] = " "
        visited.add((nx, ny))
        stack.append((nx, ny))
    grid[1][0] = " "            # entrance
    grid[2 * height - 1][2 * width] = " "  # exit
    return grid

def solve(grid, width, height):
    start, goal = (1, 0), (2 * height - 1, 2 * width)
    stack, came = [start], {start: None}
    while stack:
        cur = stack.pop()
        if cur == goal:
            break
        r, c = cur
        for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            nxt = (r + dr, c + dc)
            if nxt not in came and 0 <= nxt[0] < len(grid) and 0 <= nxt[1] < len(grid[0]) and grid[nxt[0]][nxt[1]] != "#":
                came[nxt] = cur
                stack.append(nxt)
    node = goal
    while node is not None:
        r, c = node
        if grid[r][c] == " ":
            grid[r][c] = "."
        node = came.get(node)

def main():
    p = argparse.ArgumentParser(description="Generate an ASCII maze (optionally solved).")
    p.add_argument("--width", type=int, default=10, help="Maze width in cells (default 10)")
    p.add_argument("--height", type=int, default=6, help="Maze height in cells (default 6)")
    p.add_argument("--seed", type=int, default=None, help="Random seed for a reproducible maze")
    p.add_argument("--solve", action="store_true", help="Show the solution path with '.'")
    args = p.parse_args()
    if args.width < 2 or args.height < 2:
        print("Error: width and height must be at least 2.")
        return 1
    grid = generate(args.width, args.height, args.seed)
    if args.solve:
        solve(grid, args.width, args.height)
    print("\n".join("".join(row) for row in grid))
    return 0

if __name__ == "__main__":
    sys.exit(main())
