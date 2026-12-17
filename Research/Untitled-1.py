class connectFour():
    def __init__(self):
        self.board = [[0]*7 for i in range(6)]
        self.colHeights = [0]*7
        self.recent = (-1,-1)
        self.rows = set(range(6))
        self.cols = set(range(7))
    
    def playMove(self, player, column):
        if self.colHeights[column]==6:
            return False
        self.board[self.colHeights[column]][column] = player
        self.recent = (self.colHeights[column],column)
        self.colHeights[column] += 1
        return True
    
    def checkVictory(self, player):
        x = self.recent[0]
        y = self.recent[1]
        desired = 0
        if player==-1:
            desired = -4
        else:
            desired = 4
            
        for i in range(-3,1):
            sigma = 0
            for j in range(i,i+4):
                if x in self.rows and y+j in self.cols:
                    sigma += self.board[x][y+j]
            if sigma==desired:
                return True
        for i in range(-3,1):
            sigma = 0
            for j in range(i,i+4):
                if x+j in self.rows and y+j in self.cols:
                    sigma += self.board[x+j][y+j]
            if sigma==desired:
                return True
        for i in range(-3,1):
            sigma = 0
            for j in range(i,i+4):
                if x+j in self.rows and y-j in self.cols:
                    sigma += self.board[x+j][y-j]
            if sigma==desired:
                return True
        for i in range(-3,1):
            sigma = 0
            for j in range(i,i+4):
                if x+j in self.rows and y in self.cols:
                    sigma += self.board[x+j][y]
            if sigma==desired:
                return True
        return False

def playGame(input):
    connect = connectFour()
    for i, a in enumerate(input):
        if i==42:
            break
        player = 0
        if i%2==0:
            player = 1
        else:
            player = -1
        
        y = connect.playMove(player, a)
        if y:
            z = connect.checkVictory(player)
            if z:
                if player==-1:
                    player = 2
                return "player " + str(player) + " has won the game on turn " + str((i+1))
        else:
            if player==-1:
                player = 2
            return "error! player " + str(player) + " has made an illegal move on turn " + str((i+1))
        
    return "The game is over, and has ended in a tie"
