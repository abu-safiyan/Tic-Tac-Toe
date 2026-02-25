import tkinter as tk
import random
def new_game():
    global player, buttons
    player=random.choice(['x', 'o'])
    label.config(text=f'{player}\'s turn')
    for r in range(3):
        for c in range(3):
            buttons[r][c]['text']=''
            buttons[r][c]['bg']='#f0f0f0'
            buttons[r][c].config(state='normal')
def empty_spaces():
    global buttons
    for r in range(3):
        for c in range(3):
            if buttons[r][c]['text']=='':
                return True
    return False
def check_winner():
    global player, buttons
    for i in range(3):
        if buttons[i][0]['text']==buttons[i][1]['text']==buttons[i][2]['text']==player:
            buttons[i][0].config(bg='#00ff00')
            buttons[i][1].config(bg='#00ff00')
            buttons[i][2].config(bg='#00ff00')
            return True
        elif buttons[0][i]['text']==buttons[1][i]['text']==buttons[2][i]['text']==player:
            buttons[0][i].config(bg='#00ff00')
            buttons[1][i].config(bg='#00ff00')
            buttons[2][i].config(bg='#00ff00')
            return True
    if buttons[0][0]['text']==buttons[1][1]['text']==buttons[2][2]['text']==player:
        buttons[0][0].config(bg='#00ff00')
        buttons[1][1].config(bg='#00ff00')
        buttons[2][2].config(bg='#00ff00')
        return True
    elif buttons[0][2]['text']==buttons[1][1]['text']==buttons[2][0]['text']==player:
        buttons[0][2].config(bg='#00ff00')
        buttons[1][1].config(bg='#00ff00')
        buttons[2][0].config(bg='#00ff00')
        return True
    elif empty_spaces()==False:
        return 'Tie'
    else:
        return False
def next_turn(row, col):
    global player, buttons
    if buttons[row][col]['text']!='':
        return
    buttons[row][col].config(text=player)
    win=check_winner()
    if win==True:
        label.config(text=f'{player} won.')
    elif win==False:
        player='o' if player=='x' else 'x'
        label.config(text=f'{player}\'s turn')
    elif win=='Tie':
        label.config(text='It\'s a Tie')
    if win!=False:
        for r in range(3):
            for c in range(3):
                buttons[r][c].config(state='disabled')
window=tk.Tk()
window.title('Tic Tac Toe')
player=random.choice(['x', 'o'])
label=tk.Label(window, text=player+'\'s turn', font=('consolas', 40))
label.pack()
restart_button=tk.Button(window, text='Restart', font=('consolas', 20), command=new_game)
restart_button.pack()
buttons=[[0,0,0], [0,0,0], [0,0,0]]
frame=tk.Frame(window)
frame.pack()
for r in range(3):
    for c in range(3):
        buttons[r][c]=tk.Button(frame, text='', font=('consolas', 20), width=5, height=2,
                        command=lambda row=r, col=c: next_turn(row, col))
        buttons[r][c].grid(row=r, column=c)
window.mainloop()