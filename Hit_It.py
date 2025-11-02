from turtle import *
class Sprite(Turtle):
    def __init__(self, x, y, color, shape, step):
        super().__init__()
        self.penup()
        self.goto(x, y)
        self.color(color)
        self.shape(shape)
        self.speed(8)
        self.step = step

    def move_left(self):
        self.goto(self.xcor() - self.step, self.ycor())

    def move_right(self):
        self.goto(self.xcor() + self.step, self.ycor())

    def move_up(self):
        self.goto(self.xcor(), self.ycor() + self.step)

    def move_down(self):
        self.goto(self.xcor(), self.ycor() - self.step)

    def is_collide(self, sprite):
        dist = self.distance(sprite.xcor(), sprite.ycor())
        if dist < 30:
            return True
        else:
            return False

    def set_move(self, x_start, y_start, x_end, y_end):
        self.x_start = x_start
        self.y_start = y_start
        self.x_end = x_end
        self.y_end = y_end
        self.setheading(self.towards(x_end, y_end))
    
    def make_step(self):
        self.forward(self.step)
        if self.distance(self.x_end, self.y_end) < self.step:
            self.set_move(self.x_end, self.y_end, self.x_start, self.y_start)

pl = Sprite(0, -100, 'yellow', 'circle', 10)
scr = pl.getscreen()
scr.listen()
scr.onkey(pl.move_left, "Left")
scr.onkey(pl.move_right, "Right")
scr.onkey(pl.move_up, "Up")
scr.onkey(pl.move_down, "Down")
goal = Sprite(-20, 20, 'green', 'triangle', 0)
enemy1 = Sprite(-100, -50, 'red', 'square', 10)
enemy2 = Sprite(90, -30, 'red', 'square', 10)
enemy1.set_move(150, -50, -150, -50)
enemy2.set_move(-150, -30, 150, -30)
total = 0
w = Turtle()
w.color('black')
w.hideturtle()
w.penup()
w.goto(0, 100)

while total < 3:
    enemy1.make_step()
    enemy2.make_step()
    if pl.is_collide(goal):
        pl.goto(0, -100)
        total += 1
        w.clear()
        w.write(total, font = ('Arial', 18, 'bold'))
    elif pl.is_collide(enemy1) or pl.is_collide(enemy2):
        goal.hideturtle()
        break
enemy1.hideturtle()
enemy2.hideturtle()