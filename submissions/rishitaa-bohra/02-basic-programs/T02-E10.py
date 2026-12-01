def winner(board):
    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  
        (0, 4, 8), (2, 4, 6)              
    ]
    for a,b,c in wins:
        if board[a]!=" " and board[a]==board[b]==board[c]:
            return board[a]
    return None


#def reneder(board):

def play():
    l=[" "]*9
    player="X"
    while " " in l:
        try:
            pos=int(input())
        except ValueError:
            print("not a number")
            continue
        if pos>9 or pos<1:
            print("not a number")
            continue
        if l[pos-1]!=" ":
            print("cell taken")
            continue
        l[pos-1]=player
        if player=="X":
            player="O"
        else:
            player="X"
        if winner(l)!=None:
            return winner(l)
    return winner(l)

print(play())