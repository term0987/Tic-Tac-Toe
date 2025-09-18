import sys
Theboard = {'top-L':'', 'top':'', 'top-R':''
            ,'mid-L':'', 'mid':'', 'mid-R':''
            , 'bot-L':'', 'bot':'', 'bot-R':''}
Num = {1 :'top-L', 2 :'top', 3 :'top-R'
        ,4 :'mid-L', 5 :'mid', 6 :'mid-R'
        , 7 :'bot-L', 8 :'bot', 9 :'bot-R'}
winlines = [[1,2,3],[4,5,6],[7,8,9],[1,4,7],[2,5,8],[3,6,9],[1,5,9],[3,5,7]]
def check(winlines,Num,Theboard):
    for a,b,c in winlines:
        if Theboard[Num[a]]==Theboard[Num[b]]==Theboard[Num[c]]=='X' or Theboard[Num[a]]==Theboard[Num[b]]==Theboard[Num[c]]=='O':
            return True
    return None
def print_board(board):
    print(f'{board['top-L']} {board['top']} {board['top-R']}')
    print('=+=+=+')
    print(f'{board['mid-L']} {board['mid']} {board['mid-R']}')
    print('=+=+=+')
    print(f'{board['bot-L']} {board['bot']} {board['bot-R']}')
    print('=+=+=+')
turn = 'X'
for i in range(9):
    print_board(Theboard)
    print('Turn for '+ turn +'. Move on which place')
    move = input()
    Theboard[move] = turn
    if check(winlines,Num,Theboard):
        print(f'{turn} win')
        break
    if turn == 'X':
        turn = 'O'
    else:
        turn = 'X'
    if i == 8:
        print('Draw')
   