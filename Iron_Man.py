import turtle

# ------------------------------
#        IRON MAN CLASS
# ------------------------------

class IronManPart:
    def __init__(self, coords, start_point, fill_color="yellow"):
        self.coords_left = coords[0]
        self.coords_right = coords[1]
        self.start = start_point
        self.fill_color = fill_color

    def draw(self):
        turtle.penup()                          #Pull the pen up – no drawing when moving.
        turtle.goto(self.start)                 #go to start point
        turtle.pendown()                        #Pull the pen down – drawing when moving.

        turtle.color(self.fill_color)                 # pen color
        turtle.begin_fill()                     #To be called just before drawing a shape to be filled.

        # Draw left side
        for (x, y) in self.coords_left:
            turtle.goto(x, y)

        # Draw right side
        for (x, y) in self.coords_right:
            turtle.goto(x, y)

        turtle.end_fill()                       #Fill the shape drawn after the last call to begin_fill().


# ------------------------------
#        FACE COORDINATES
# ------------------------------

face_one = [
  [(-40, 120), (-70, 260), (-130, 230), (-170, 200), (-170, 100), (-160, 40), (-170, 10),
   (-150, -10), (-140, 10), (-40, -20), (0, -20)],

  [(0, -20), (40, -20), (140, 10), (150, -10), (170, 10), (160, 40),
   (170, 100), (170, 200), (130, 230), (70, 260), (40, 120), (0, 120)]
]

face_two = [
  [(-40, -30), (-50, -40), (-100, -46), (-130, -40), (-176, 0), (-186, -30),
   (-186, -40), (-120, -170), (-110, -210), (-80, -230), (-64, -210), (0, -210)],

  [(0, -210), (64, -210), (80, -230), (110, -210), (120, -170),
   (186, -40), (186, -30), (176, 0), (130, -40), (100, -46), (50, -40),
   (40, -30), (0, -30)]
]

face_three = [
  [(-60, -220), (-80, -240), (-110, -220), (-120, -250), (-90, -280),
   (-60, -260), (-30, -260), (-20, -250), (0, -250)],

  [(0, -250), (20, -250), (30, -260), (60, -260), (90, -280), (120, -250),
   (110, -220), (80, -240), (60, -220), (0, -220)]
]



turtle.hideturtle()                 # hide the cursor on the screen
turtle.bgcolor("darkred")           # set the backgrund color
turtle.setup(500, 600)              # set width , height in pixels
turtle.speed(2)                     # set the drawing speed

# ------------------------------
#   CREATE IRON MAN OBJECTS
# ------------------------------
#define starting  coordinates for the faces 
face_one_start = (0,120)
face_two_start = (0,-30)
face_three_start = (0,-220)

part1 = IronManPart(face_one, face_one_start)
part2 = IronManPart(face_two, face_two_start)
part3 = IronManPart(face_three, face_three_start)

# ------------------------------
#         DRAW ALL PARTS
# ------------------------------

part1.draw()
part2.draw()
part3.draw()

turtle.done()        # Keeps the turtle graphics window open after finishing the drawing

