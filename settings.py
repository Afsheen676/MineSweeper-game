WIDTH=1440
HEIGHT=720
GRID_SIZE=6 # if we write odd no. then we use // in mines_count bcz we can't have 2.5 mines, we can only have 2 or 3 mines, so we use // to round it down to the nearest whole number
CELL_COUNT=GRID_SIZE**2
MINES_COUNT=(CELL_COUNT) // 4
# by clicking cell(1,1) we found there is mine
# we want to show the number of mines around this cell,
# so we check the surrounding cells 
# (0,0), 
# (0,1), 
# (0,2), 
# (1,0), 
# (1,2), 
# (2,0), 
# (2,1), 
# (2,2) and count how many mines are there and show that number on the cell(1,1)