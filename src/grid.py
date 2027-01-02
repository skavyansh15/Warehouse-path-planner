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
    start = ()
    goal = ()
    #changing the exact values for walls and start, end points.
    for r in range (0,rows):
        for c in range (0,cols):
            if lines[r][c]=="#":
                grid[r,c] = 1
            elif lines[r][c]=="S":
                start = (r,c)
            elif lines[r][c]=="G":
                goal = (r,c)
    if len(start)==0:
        raise ValueError("Start point not found. Please check the map.")
    if len(goal)==0:
        raise ValueError("End point not found. Please check the map.")
    return grid, start, goal

if __name__ == "__main__":
    print(load_files("maps/tiny_test.txt"))

# def in_bounds(grid, cell):
