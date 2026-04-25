import turtle as turt
import random
import time

step_size = 20  # pixels per move step
speed = 0.1     # seconds between each frame (lower = faster)
high_score = 0
run = True

# ── Screen setup ──────────────────────────────────────────────
screen = turt.Screen()
screen.title("Snake Game Test Demo")
screen.bgcolor("white")
screen.setup(width=600, height=600)
screen.tracer(0)  # disable auto-update; we call screen.update() manually

# ── Snake head ────────────────────────────────────────────────
snake_head = turt.Turtle()
snake_head.shape("square")
snake_head.color("black")
snake_head.penup()
snake_head.goto(0, 0)
snake_head.direction = "Stop"

# ── Apple ─────────────────────────────────────────────────────
apple = turt.Turtle()
apple.shape(random.choice(["square", "circle", "triangle"]))
apple.color(random.choice(["red", "blue", "orange"]))
apple.penup()
apple.goto(random.randint(-13, 13) * step_size,
           random.randint(-13, 13) * step_size)

# ── Score display ─────────────────────────────────────────────
score_display = turt.Turtle()
score_display.hideturtle()
score_display.penup()
score_display.goto(0, 260)
score_display.write("Score: 0   High-Score: 0", align="center",
                    font=("Times New Roman", 20, "bold"))

# ── Directional input functions ───────────────────────────────

def go_up():
    if snake_head.direction != "down":   # prevent reversing direction
        snake_head.direction = "up"

def go_down():
    if snake_head.direction != "up":
        snake_head.direction = "down"

def go_left():
    if snake_head.direction != "right":
        snake_head.direction = "left"

def go_right():
    if snake_head.direction != "left":
        snake_head.direction = "right"


# ── Movement function (advances the head one step) ───────────
def move():
    if snake_head.direction == "up":
        snake_head.sety(snake_head.ycor() + step_size)

    elif snake_head.direction == "down":
        snake_head.sety(snake_head.ycor() - step_size)

    elif snake_head.direction == "left":    # The center of the window is the origin (0,0).
        snake_head.setx(snake_head.xcor() - step_size)  # Left and down are negative coordinates.

    elif snake_head.direction == "right":
        snake_head.setx(snake_head.xcor() + step_size)


# ── Key bindings ──────────────────────────────────────────────
# sc.listen() tells the screen to watch for keyboard events
screen.listen()
screen.onkeypress(go_up,    "w")
screen.onkeypress(go_down,  "s")
screen.onkeypress(go_left,  "a")
screen.onkeypress(go_right, "d")


# ── Helper: reset the snake after hitting a wall or itself ────
def reset_snake(body_segments, score):
    time.sleep(1)
    snake_head.goto(0, 0)
    snake_head.direction = "Stop"
    for segment in body_segments:
        segment.goto(1000, 1000)   # hide segments off-screen
    body_segments.clear()
    score_display.clear()
    score_display.write(f"Score: 0   High-Score: {high_score}",
                        align="center", font=("Times New Roman", 20, "bold"))
    return 0  # returns the reset score


# ── Main game loop ────────────────────────────────────────────
body_segments = []
score = 0

while run:
    try:
        screen.update()
        time.sleep(speed)

        # 1. Move body segments first (each segment follows the one in front)
        for index in range(len(body_segments) - 1, 0, -1):
            x = body_segments[index - 1].xcor()
            y = body_segments[index - 1].ycor()
            body_segments[index].goto(x, y)

        if body_segments:
            body_segments[0].goto(snake_head.xcor(), snake_head.ycor())

        # 2. Move the head
        move()

        # 3. Wall collision — reset if snake leaves the play area
        if abs(snake_head.xcor()) > 290 or abs(snake_head.ycor()) > 290:
            score = reset_snake(body_segments, score)

        # 4. Apple collision — grow snake and update score
        elif snake_head.distance(apple) < 20:
            apple.goto(random.randint(-13, 13) * step_size,
                       random.randint(-13, 13) * step_size)

            new_segment = turt.Turtle()
            new_segment.shape("square")
            new_segment.color("purple")
            new_segment.penup()
            body_segments.append(new_segment)

            score += 1
            if score > high_score:
                high_score = score

            score_display.clear()
            score_display.write(f"Score: {score}   High-Score: {high_score}",
                                align="center", font=("Times New Roman", 20, "bold"))

        # 5. Self collision — reset if head touches a body segment
        for segment in body_segments:
            if segment.distance(snake_head) < 15:
                score = reset_snake(body_segments, score)
                break

    except turt.Terminator:
        run = False
