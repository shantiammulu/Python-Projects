from tkinter import *
import random

GAME_WIDTH=500
GAME_HEIGHT=500
SPEED=120
SPACE_SIZE=20#how large are the items like food or snake
BODY_PARTS=3
SNAKE_COLOR="#00FF00"
FOOD_COLOR="#FF0000"
BACKGROUND_COLOR="#000000"
class Snake:
    def __init__(self):
        self.body_size=BODY_PARTS
        self.coordinates=[]
        self.squares=[]
        #initially the snake is going to be kept at the beginning (0,0)
        for i in range(0,BODY_PARTS):
            self.coordinates.append([0,0])
        for x,y in self.coordinates:
            square=canvas.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE,fill=SNAKE_COLOR)
            self.squares.append(square)

class Food:
    def __init__(self):
        x=random.randrange(0,(GAME_WIDTH//SPACE_SIZE)-1)*SPACE_SIZE
        y=random.randrange(0,(GAME_HEIGHT//SPACE_SIZE)-1)*SPACE_SIZE
        self.coordinates=[x,y]
        canvas.create_oval(x,y,x+SPACE_SIZE,y+SPACE_SIZE,fill=FOOD_COLOR,tag="food") 
def next_turn(snake,food):
    x,y=snake.coordinates[0]

    if direction=='up':
        y-=SPACE_SIZE
    elif direction=='down':
        y+=SPACE_SIZE
    elif direction=='left':
        x-=SPACE_SIZE
    elif direction=='right':
        x+=SPACE_SIZE
    snake.coordinates.insert(0,(x,y))
    square=canvas.create_rectangle(x,y,x+SPACE_SIZE,y+SPACE_SIZE,fill=SNAKE_COLOR)
    snake.squares.insert(0,square)
    if x==food.coordinates[0] and y==food.coordinates[1]:
        global score
        score+=1
        label.config(text=f"Score:{score}")
        canvas.delete("food")
        food=Food()
    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]
    if check_collision(snake):
        game_over()
    else:
        window.after(SPEED,next_turn,snake,food)
def change_direction(new_direction):
    global direction
    if new_direction=="up" and direction!="down":
        direction='up'
    elif new_direction=="left" and direction!="right":
        direction='left'
    elif new_direction=='right' and direction!="left":
        direction="right"
    elif new_direction=='down' and direction!="up":
        direction='down'
def check_collision(snake):
    head_x,head_y=snake.coordinates[0]
    if head_x<0 or head_x>=GAME_WIDTH:
        return True
    if head_y<0 or head_y>=GAME_HEIGHT:
        return True 
    return False
def game_over():
    canvas.delete(ALL)
    canvas.create_text(GAME_WIDTH/2,GAME_HEIGHT/2,
    text="game over",
    fill="red",
    font=("Arial,90"))

window=Tk()
window.title("Snake game")
window.resizable(False,False)

score=0
direction='down'

label=Label(window,text="Score:{}".format(score),font=("consolas",40))
label.pack()
canvas=Canvas(window,bg=BACKGROUND_COLOR,height=GAME_HEIGHT,width=GAME_WIDTH)
canvas.pack()

window.update()
window_width=window.winfo_width()
window_height=window.winfo_height()
screen_width=window.winfo_screenwidth()
screen_height=window.winfo_screenheight()
x=int((screen_width/2)-(window_width/2))
y=int((screen_height/2)-(window_height/2))
window.geometry(f"{window_width}x{window_height}+{x}+{y}")
window.bind("<Left>",lambda e:change_direction("left"))
window.bind("<Right>",lambda e:change_direction("right"))
window.bind("<Up>",lambda e:change_direction("up"))
window.bind("<Down>",lambda e:change_direction("down"))
snake=Snake()
food=Food()
next_turn(snake,food)
window.mainloop()