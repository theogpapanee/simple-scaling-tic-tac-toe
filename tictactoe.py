import pygame
from enum import Enum
# from sys import exit 

SCREEN_DIM = 900
pygame.init()
screen = pygame.display.set_mode((SCREEN_DIM, SCREEN_DIM))
clock = pygame.time.Clock()
running = True 
moves = 0

class Status(Enum):
    EMPTY = 0
    X = 1
    O = 2

class Game_Status(Enum):
    IN_PROGRESS = 0
    X_WIN = 1
    O_WIN = 2
    TIE = 3
    ERROR = 4

class Grid_block:
    def __init__(self, rect, board_coords):        
        self.rect = rect
        self.board_coords = board_coords

    def get_rect(self):
        return self.rect

    def get_surf(self):
        return self.surf

class Curr_game:
    def __init__(self, board_size):
        self.rows = [[0,0] for _ in range(board_size)]
        self.cols = [[0,0] for _ in range(board_size)]
        self.diag = [0,0] 
        self.inv_diag = [0,0]
        self.board_size = board_size
        self.game_grid = [[Status.EMPTY for i in range(board_size)] for i in range(board_size)]
        self.moves = 0
        self.game_status = Game_Status.IN_PROGRESS
        self.stickers = []
        self.REC_DIM = SCREEN_DIM//board_size
        self.blocks = []
        for x in range(board_size):
            for y in range(board_size):
                # create rect 
                rect = pygame.Rect(x * self.REC_DIM, y * self.REC_DIM, self.REC_DIM, self.REC_DIM)
                block = Grid_block(rect, (y, x))
                self.blocks.append(block)
        
        for block in self.blocks:
            pygame.draw.rect(screen, "grey", block.get_rect()) 

        for i in range(board_size - 1):
            pygame.draw.line(screen, "black", (0, self.REC_DIM * (i + 1)), (SCREEN_DIM, self.REC_DIM * (i + 1)), width=3)
            pygame.draw.line(screen, "black", (self.REC_DIM * (i + 1), 0), (self.REC_DIM * (i + 1), SCREEN_DIM), width=3)

    def board_win(self, row, col, player):
        return self.rows[row][player] == self.board_size or self.cols[col][player] == self.board_size or self.diag[player] == self.board_size or self.inv_diag[player] == self.board_size

    def check_win(self, row, col, player):
        if self.moves == self.board_size **2 - 1:
            self.game_status = Game_Status.TIE
        idx = 0 if player == Status.X else 1
        self.rows[row][idx] += 1
        self.cols[col][idx] += 1
        if row == col: self.diag[idx] += 1
        if row + col == self.board_size - 1: self.inv_diag[idx] += 1

        return self.board_win(row, col, idx)

    def track_pos(self, row, col, player):
        if self.game_grid[row][col] != Status.EMPTY:
            return False 
        self.game_grid[row][col] = player 
        return True

    def turn_status(self):
        return Status.X if self.moves % 2 == 0 else Status.O 

    def make_move(self, row, col):
        if self.game_status != Game_Status.IN_PROGRESS:
            return self.game_status

        player = self.turn_status() 
        if self.track_pos(row, col, player):
            if self.check_win(row, col, player):
                self.game_status = Game_Status.X_WIN if player == Status.X else Game_Status.O_WIN
            if self.moves == self.board_size ** 2:
                self.game_status = Game_Status.TIE
            self.moves += 1
            self.render()
            return self.game_status 
        return Game_Status.ERROR
    
    def render(self):
        x_surf_unscaled = pygame.image.load('X.png').convert_alpha()
        o_surf_unscaled = pygame.image.load('O.png').convert_alpha()
        x_surf = pygame.transform.scale(x_surf_unscaled, (self.REC_DIM * 1.0, self.REC_DIM * 1.0))
        o_surf = pygame.transform.scale(o_surf_unscaled, (self.REC_DIM * 1.0, self.REC_DIM * 1.0))
        for row in range(len(self.game_grid)):
            for col in range(len(self.game_grid[0])):
                if self.game_grid[row][col] == Status.EMPTY:
                    pass 
                elif self.game_grid[row][col] == Status.X:
                    screen.blit(x_surf, (col * self.REC_DIM, row * self.REC_DIM))
                else:
                    screen.blit(o_surf, (col * self.REC_DIM, row * self.REC_DIM))

# scale whatever size board you want
curr_game = Curr_game(3)

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False     
        
    if pygame.mouse.get_just_released()[0]:
        pos = pygame.mouse.get_pos()
        for block in blocks:
            if block.get_rect().collidepoint(pos):
                val = curr_game.make_move(block.board_coords[0], block.board_coords[1])
                #handle whatever given game_status
                print(val)
                break
    
    pygame.display.flip()

    clock.tick(60)



pygame.quit()
