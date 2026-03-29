from tkinter import Button, Label
import random
import settings
import ctypes
import sys

class Cell:
    all = []
    cell_count = settings.CELL_COUNT
    cell_count_label_object = None
    def __init__(self,x, y, is_mine=False): # constructor
        self.x = x
        self.y = y
        self.is_mine = is_mine
        self.is_opened = False
        self.is_mine_candidate = False
        self.cell_btn_object = None   
        # Append the object to the Cell.all list
        Cell.all.append(self)

    def create_btn_object(self, location):
        btn = Button(
            location,
            width=12,
            height=4,
        )
        btn.bind('<Button-1>', self.left_click_actions ) # left click, (): you're not calling this method, u'r pausing the referance
        btn.bind('<Button-3>', self.right_click_actions ) # right click
        self.cell_btn_object = btn
    @staticmethod # this is a static method, it means that we can call this method without creating an object of the class, we can call it directly from the class, because this method is not related to any specific object, it's related to the class itself
    def create_cell_count_label(location):
        lbl = Label(
            location,
            bg='black',
            fg='white',
            text=f"Cells Left: {Cell.cell_count}",
            font=("", 30)
        )
        Cell.cell_count_label_object = lbl
    
    def left_click_actions(self, event):
        if self.is_mine:
            self.show_mine()
        else:
            if self.surronded_cells_mines_length == 0:
                for cell_obj in self.surronded_cells:
                    cell_obj.show_cell()
            self.show_cell()
            #If mines count is equal to the cells, player won
            if Cell.cell_count == settings.MINES_COUNT:
                ctypes.windll.user32.MessageBoxW(0, "Congratulations! You won the game!", "Game Over", 0)
                sys.exit()
        
        # Cancel the left click and right click events if the cell is already opened
        self.cell_btn_object.unbind('<Button-1>')
        self.cell_btn_object.unbind('<Button-3>')

    def get_cell_by_axis(self, x, y):
        # We want to return a cell object based on the value of x and y
        for cell in Cell.all:
            if cell.x == x and cell.y == y:
                return cell
            
    @property   
    def surronded_cells(self):
        cells = [
            self.get_cell_by_axis(self.x - 1, self.y -1), # top left
            self.get_cell_by_axis(self.x - 1, self.y), # top middle
            self.get_cell_by_axis(self.x - 1, self.y + 1), # top right
            self.get_cell_by_axis(self.x, self.y - 1), # middle left
            self.get_cell_by_axis(self.x, self.y + 1), # middle right
            self.get_cell_by_axis(self.x + 1, self.y - 1), # bottom left
            self.get_cell_by_axis(self.x + 1, self.y), # bottom middle
            self.get_cell_by_axis(self.x + 1, self.y + 1) # bottom right
        ]
        
        cells = [cell for cell in cells if cell is not None] # this is to remove the None values from the list, because if we click on the top left cell, then there will be no cells on the top and left side, so those will be None, we want to remove those None values from the list
        return cells
    
    @property
    def surronded_cells_mines_length(self):
        counter = 0
        for cell in self.surronded_cells:
            if cell.is_mine:
                counter += 1
        return counter
    
    def show_cell(self):
        if not self.is_opened:
            Cell.cell_count -= 1
            self.cell_btn_object.configure(text=self.surronded_cells_mines_length)
            # Replace the text of cell coount label with the newer count
            if Cell.cell_count_label_object:
                Cell.cell_count_label_object.configure(
                    text=f"Cells Left: {Cell.cell_count}"
                )
            # If this cell is mine candidate then we will change the color of the cell to orange, 
            # but if it's not mine candidate then we will change the color of the cell to SystemButtonFace
            self.cell_btn_object.configure(
                bg='SystemButtonFace' if not self.is_mine_candidate else 'orange'
            )

        # Mark the cell as opened (Use it as the last line of this method)
        self.is_opened = True

    def show_mine(self):
        self.cell_btn_object.configure(bg='red')
        ctypes.windll.user32.MessageBoxW(0, "You clicked on a mine!", "Game Over", 0)
        sys.exit()

    def right_click_actions(self, event):
        if not self.is_mine_candidate:
            self.cell_btn_object.configure(
                bg='orange'
            )
            self.is_mine_candidate = True
        else:
            self.cell_btn_object.configure(
                bg='SystemButtonFace'
            )
            self.is_mine_candidate = False

    @staticmethod
    def randomize_mines():
        picked_cells = random.sample(
            Cell.all, settings.MINES_COUNT
        )
        for picked_cell in picked_cells:
            picked_cell.is_mine = True  

    def __repr__(self):
        return f"Cell({self.x}, {self.y})"