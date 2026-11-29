import random

tictacboard = {'top-l': ' ','top-m':' ','top-r':' ','cen-l':' ','cen-m':' ','cen-r':' ','bot-l': ' ','bot-m':' ','bot-r':' '}
keys = ['top-l','top-m','top-r','cen-l','cen-m','cen-r','bot-l','bot-m','bot-r']

def board(b):
	print(b['top-l']+"|"+b['top-m']+"|"+b['top-r'])
	print("-----")
	print(b['cen-l']+"|"+b['cen-m']+"|"+b['cen-r'])
	print("-----")
	print(b['bot-l']+"|"+b['bot-m']+"|"+b['bot-r'])


#winning conditions
positions = list(tictacboard.keys())
win = [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]

def checkwin(boar):
	for a,b,c in win:
		if(boar[positions[a]] == boar[positions[b]] == boar[positions[c]]):
			return True
	

def play():

	#player's turn
	
	pos = input("which position you want it to be:")
	
	while pos not in keys:
		pos = input("enter a valid position")

	if tictacboard[pos] != ' ':
		print("the position is already filled")
		board(tictacboard)
		pos = input("which position you want it to be:")
	else:
		tictacboard[pos] = 'o'
		board(tictacboard)

	#computer's turn

	print("computer's turn")
	r = random.randint(0,6)
	tictacboard[keys[r]] = 'x'
	board(tictacboard)


play()