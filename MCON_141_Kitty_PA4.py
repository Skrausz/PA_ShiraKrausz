import turtle

screen = turtle.Screen()
screen.setup(950, 800)
#personilization, bgcolor is now blue
screen.bgcolor("Blue")
screen.title("Kitty Adventure")

screen.register_shape("pinkkittysm-2.gif")

cat = turtle.Turtle()
cat.shape("pinkkittysm-2.gif")
cat.penup()
cat.goto(-300, -100)

speed = 0

def move_cat():
    cat.setx(cat.xcor() + speed)

    if cat.xcor() > 600:
        cat.setx(-600)

    if cat.xcor() < -600:
        cat.setx(600)

    screen.ontimer(move_cat, 30)
    # calling it every 30 sec


def move_right():
    global speed
    speed = 5

def move_left():
    global speed
    speed = -5

def stop_cat():
    global speed
    speed = 0

#new feature: slows speed. If negative speed add, if positive speed subtract.
def slower():
    global speed
    if speed < 0:
        speed +=1
    elif speed > 0:
        speed -= 1

# can move cat once down, by changing y coordinate
def down():
    cat.sety(-200)

screen.onkeypress(move_right, "Right")
screen.onkeypress(move_left, "Left")
screen.onkeypress(stop_cat, "space")
screen.onkeypress(slower,"s" )
#new keyboard shortcut
screen.onkeypress(down, "Down")

move_cat()

screen.listen()
screen.mainloop()

'''I chose to use  the Kitty's Bicycle Adventure. I added the s button to slow down. The function that handles that event is called slower(). I changed the background color to blue as a personilization.'''