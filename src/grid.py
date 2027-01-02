import numpy as np
#Load and read the file, check for jagged rows and get the number of rows and columns.
def load_files(filepath):
    with open(filepath, "r") as f:
        lines = f.read().splitlines()
    #Checking the row length
    row_length = []
    for line in lines:
        row_length.append(len(line))
    # if set contains more than one value that means there is a line of different length.
    if len(set(row_length))>1:
        raise ValueError("Warning! the map is jagged, all rows are not of same length")
    # the length of whole "lines" list will be the number of rows and the length of any one element will be the number of columns.
    rows = len(lines)
    cols = len(lines[0])
    #intializing a map , a start point and end point tuple
    grid = np.zeros((rows,cols), dtype=int)
    start = None
    goal = None
    #changing the exact values for walls and start, end points.
    for r in range (0,rows):
        for c in range (0,cols):
            if lines[r][c]=="#":
                grid[r,c] = 1
            elif lines[r][c]=="S":
                start = (r,c)
            elif lines[r][c]=="G":
                goal = (r,c)
    if start is None:
        raise ValueError("Start point not found. Please check the map.")
    if goal is None:
        raise ValueError("End point not found. Please check the map.")
    return grid, start, goal

# this function checks if the value is in the boundary of the map or not. Cell is a tuple.
def in_bounds(grid,cell):
    r,c = cell
    rows, cols = grid.shape
    return 0<= r < rows and 0 <= c < cols
#Checks whether the given cell is free to move or there is any wall/obstacle.
def is_free(grid,cell):
    r,c = cell
    return grid[r,c]==0
#Checks whether the adjacent cells are valid, if yes, then add the coordinate to the list.
def get_neighbours(grid,start):
    r,c = start
    dr = [1,-1,0,0]        
    dc = [0,0,1,-1]
    neighbour = []
    for i  in range(0,4):
        rr = r+dr[i]
        cc = c+dc[i]
        cell = (rr,cc)
        if in_bounds(grid, cell) and is_free(grid,cell):
            neighbour.append(cell)
    return neighbour

if __name__ == "__main__":
    grid, start, goal = load_files("maps/tiny_test.txt")
    print("Grid:\n", grid)
    print("Start:", start, "| Goal:", goal)
    print("Neighbors of start:", get_neighbours(grid, start))