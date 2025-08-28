import math

def new_board():
    board={}
    return board

def is_free(tmp_board,x,y):
    if tmp_board.get((x,y)) is None:
        return True
    else:
        return False 

def get_piece(tmp_board,x,y):
    if is_free(tmp_board,x,y):
        return False
    else:
        return tmp_board[(x,y)]

def place_piece(board,x,y,player):
    if not is_free(board,x,y):
        return False
    board.update({(x,y) : str(player)})
    return True

def remove_piece(tmp_board,x,y):
    if is_free(tmp_board,x,y):
        return False
    tmp_board.pop((x,y))
    return True

def move_piece(board,old_x,old_y,new_x,new_y):
    if get_piece(board,old_x,old_y) != False:    
        place_piece(board,new_x,new_y,get_piece(board,old_x,old_y))
        board=remove_piece(board,old_x,old_y) 
        return True
    else:
        return False

def count(temp_board,row_coloumn,coordinate, player):
    total_count = 0
    if row_coloumn == "column":
        x=coordinate
        for each in temp_board:
            if each[0] == x and temp_board[each]==player:
                total_count += 1
    if row_coloumn == "row":
        y=coordinate
        for each in temp_board:
            if each[1] == y and temp_board[each] == player:
                total_count += 1
    return total_count

def nearest_piece(board,x,y):
    dist=float('inf')
    nearest_piece = False
    for each in board:
        temp_x=each[0]
        temp_y=each[1]
        temp_dist=math.sqrt((x-temp_x)**2+(y-temp_y)**2)
        if temp_dist < dist:
            nearest_piece = each
            dist=temp_dist
    return nearest_piece

board = new_board()
#print(board)
