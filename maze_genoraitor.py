#benjamin maddux ms.larose computer projects
import random
import turtle

ROWS = 8
COLS = 8
CELL = 40
WALL_CHANCE = 0.35

def setup_screen():
    scen=turtle.Screen()
    scen.title("mazer")
    scen.setup(500, 500)
    scen.tracer(0)
    pen=turtle.Turtle()
    pen.speed(0)
    pen.hideturtle()
    return scen, pen


def carve_path(grid):
    row=0
    col= 0
    grid[row][col]=0
    while row<ROWS-1 or col<COLS - 1:
        if row== ROWS - 1:
            col+=1
        elif col== COLS - 1:
            row+=1
        else:
            move=random.choice(["right","down"])
            if move== "right":
                col +=1
            else:
                row+=1
        grid[row][col]=0


def generate_maze():
    grid=[]
    for row in range(ROWS):
        thing=[]
        for col in range(COLS):
            thing.append(1)
        grid.append(thing)
    carve_path(grid)
    for row in range(ROWS):
        for col in range(COLS):
            if grid[row][col]!=0:
                if random.random() < WALL_CHANCE:
                    grid[row][col]=1
                else:
                    grid[row][col] =0
    return grid


def draw_square(pen,x,y,color):
    pen.penup()
    pen.goto(x,y)
    pen.pendown()
    pen.fillcolor(color)
    pen.begin_fill()
    for side in range(4):
        pen.forward(CELL)
        pen.right(90)
    pen.end_fill()
    pen.penup()


def draw_maze(pen,grid):
    startx = -(COLS * CELL) / 2
    starty=(ROWS * CELL) / 2
    for row in range(ROWS):
        for col in range(COLS):
            x =startx+col*CELL
            y=starty -row* CELL
            if row==0 and col== 0:
                color="green"
            elif row== ROWS - 1 and col == COLS - 1:
                color ="red"
            elif grid[row][col] == 1:
                color="black"
            else:
                color="white"
            draw_square(pen,x,y,color)


def main():
    screen,pen=setup_screen()
    grid=generate_maze()
    draw_maze(pen, grid)
    screen.update()
    screen.mainloop()


main()
