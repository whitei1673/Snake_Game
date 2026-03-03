import time
from turtle import Turtle
from turtle import Screen
from random import randint

#Classes created by git hub user: sree-hari-s
#Created in CS-Object Oriented Programming class led by Dr. Feaver as a 4th year student

ALIGNMENT = "center"
FONT = ("Arial",20,"normal")
STARTING_POSITION = [(0,0),(-20,0),(-40,0)]
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0


class Snake:
    def __init__(self):
        self.segments = []
        self.create_snake()
        self.head = self.segments[0]
        self.head.shape("triangle")

    def create_snake(self):
        for position in STARTING_POSITION:
            self.add_segment(position)
    
    def add_segment(self,position):
        new_segment = Turtle("square")
        new_segment.color("green")
        new_segment.penup()
        new_segment.goto(position)
        self.segments.append(new_segment)

    def extend(self):
        self.add_segment(self.segments[-1].position())
            
    #Basic movement
    def move(self):
        for seg_num in range(len(self.segments)-1,0,-1):
            new_x = self.segments[seg_num-1].xcor()
            new_y = self.segments[seg_num-1].ycor()
            self.segments[seg_num].goto(new_x,new_y)
        self.head.forward(20)

    def up(self):
        if self.head.heading() != DOWN:
            self.head.setheading(UP)

    def down(self):
        if self.head.heading() != UP:
            self.head.setheading(DOWN)

    def left(self):
        if self.head.heading() != RIGHT:
            self.head.setheading(LEFT)

    def right(self):
        if self.head.heading() != LEFT:
            self.head.setheading(RIGHT) 

class Score(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.color('white')
        self.hideturtle()
        self.goto(0, 270)
        self.score = 0
        self.high_score = 0
        self.current_score()
    
    def increase_score(self):
        self.score += 1

        #Checks if score is new high score 
        if self.score > self.high_score:
            self.high_score = self.score
        self.clear()
        self.current_score()

    def current_score(self):
        self.write(f"Score: {self.score} | High Score: {self.high_score}",align = ALIGNMENT,font = FONT)

    #Resets score but keeps high score
    def reset(self):
        self.score = 0
        self.clear()
        self.goto(0, 270)
        self.current_score()

    def game_over(self):
        self.goto(0,0)
        self.write("Game Over",align = ALIGNMENT,font = FONT)
        screen.update()

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len = 0.8, stretch_wid = 0.8)
        self.color("red")
        self.speed("fastest")
        random_x = randint(-280, 280)
        random_y = randint(-280, 270)
        self.goto(random_x, random_y)
        self.refresh_food_location()

    #Respawns the food in random location
    def refresh_food_location(self):
        random_x = randint(-280, 280)
        random_y = randint(-280, 280)
        self.goto(random_x, random_y)

class Obstacle(Turtle):
    def __init__(self, position):
        super().__init__()
        self.shape("square")
        self.color("blue")
        self.penup()
        self.goto(position)
        self.shapesize(stretch_len = 1, stretch_wid = 1)

class ObstacleManager:
    def __init__(self):
        self.obstacles = []

    #Creates obstacles in random location
    def create_obstacles(self, count):
        for _ in range(count):
            while True:
                x = randint(-13, 13) * 20 # Snap to grid
                y = randint(-13, 13) * 20
                #Don't spawn in starting position
                if (x,y) not in [(0,0), (-20,0), (-40,0), (0,20), (0,-20)]:
                    self.obstacles.append(Obstacle((x,y)))
                    break

    #Clears all obstacles from board
    def clear_obstacles(self):
        for obs in self.obstacles:
            obs.hideturtle()
        self.obstacles = []

def Screen_setup():
    screen.setup(width=600, height=600)
    screen.bgcolor("lightblue")

def game(score):
    global Screen
    Screen_setup()
    screen.title("Snake Game")
    screen.tracer(0)

    snake = Snake()
    food = Food()
    score.reset()
    obstacles = ObstacleManager()
    obstacles.create_obstacles(10)

    screen.listen()
    screen.onkey(snake.up,'Up')
    screen.onkey(snake.down,'Down')
    screen.onkey(snake.left,'Left')
    screen.onkey(snake.right,'Right')

    game_is_on = True
    while game_is_on:
        screen.update()

        #Incrementaly increases snake speed
        speed = max(0.05, 0.1 - (score.score * 0.005))

        time.sleep(speed)
        snake.move()

        #Collision with food
        if snake.head.distance(food) < 15:
            food.refresh_food_location()
            score.increase_score()
            snake.extend()
            
        #Collision with wall
        if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
            game_is_on = False
            score.game_over()
        
        #Collision with snake body    
        for segment in snake.segments[1:]:
            if snake.head.distance(segment) < 10:
                game_is_on = False
                score.game_over()

        #Collision with wall
        for obstacle in obstacles.obstacles:
            if snake.head.distance(obstacle) < 15:
                game_is_on = False
                score.game_over()
                time.sleep(2)

screen = Screen()
Screen_setup()
score = Score()

while screen.textinput("Snake Game", "Do you want to play Snake Game? y/n:").lower() == "y":
    game(score)
    time.sleep(2)
    screen.clearscreen()
    Screen_setup()