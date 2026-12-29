import turtle

# Setup screen
screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Spider-Man Cartoon")

t = turtle.Turtle()
t.speed(0)
t.hideturtle()

def draw_circle(x, y, radius, color):
    t.penup()
    t.goto(x, y - radius)
    t.pendown()
    t.color(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()

def draw_polygon(points, color):
    t.penup()
    t.goto(points[0])
    t.pendown()
    t.color(color)
    t.begin_fill()
    for p in points[1:]:
        t.goto(p)
    t.goto(points[0])
    t.end_fill()

# --- HEAD (Red) ---
draw_circle(0, 50, 60, "#E31E24")

# --- WEB LINES ON HEAD (Black thin lines - drawn BEFORE face details) ---
t.pensize(1)
t.color("black")
# Radial lines from center-top of head
center_x, center_y = 0, 50
for angle in range(-70, 80, 20):
    t.penup()
    t.goto(center_x, center_y + 50)
    t.setheading(angle)
    t.pendown()
    t.forward(58)

# Circular web lines on head
for r in [15, 30, 45]:
    t.penup()
    t.goto(center_x - r, center_y)
    t.setheading(90)
    t.pendown()
    t.circle(r)

# --- FACE MASK (Black areas around eyes) ---
# Left eye mask
eye_left = [(-35, 75), (-10, 82), (-5, 72), (-12, 62), (-32, 65)]
draw_polygon(eye_left, "black")
# Right eye mask
eye_right = [(35, 75), (10, 82), (5, 72), (12, 62), (32, 65)]
draw_polygon(eye_right, "black")

# --- EYES (White) ---
# Left white eye
eye_w_left = [(-32, 74), (-12, 80), (-8, 72), (-14, 64), (-30, 66)]
draw_polygon(eye_w_left, "white")
# Right white eye
eye_w_right = [(32, 74), (12, 80), (8, 72), (14, 64), (30, 66)]
draw_polygon(eye_w_right, "white")

# --- BODY (Red torso) ---
body_points = [(-30, 50), (-40, -20), (-25, -60), (25, -60), (40, -20), (30, 50)]
draw_polygon(body_points, "#E31E24")

# --- BLUE PANTS/SKIRT AREA ---
pants_points = [(-25, -20), (-30, -60), (30, -60), (25, -20)]
draw_polygon(pants_points, "#1B3A8B")

# --- BLUE ARMS ---
draw_circle(-42, 20, 15, "#1B3A8B")
draw_circle(42, 20, 15, "#1B3A8B")

# --- RED SHOULDERS ---
draw_circle(-38, 35, 12, "#E31E24")
draw_circle(38, 35, 12, "#E31E24")

# --- BLUE LEGS ---
leg1 = [(-25, -60), (-35, -120), (-15, -120), (-10, -60)]
leg2 = [(25, -60), (35, -120), (15, -120), (10, -60)]
draw_polygon(leg1, "#1B3A8B")
draw_polygon(leg2, "#1B3A8B")

# --- RED BOOTS ---
boot1 = [(-35, -120), (-40, -150), (-20, -150), (-15, -120)]
boot2 = [(35, -120), (40, -150), (20, -150), (15, -120)]
draw_polygon(boot1, "#E31E24")
draw_polygon(boot2, "#E31E24")

# --- BLACK SPIDER LOGO ON CHEST ---
spider_points = [(0, 10), (-5, 5), (-3, 0), (0, -5), (3, 0), (5, 5)]
draw_polygon(spider_points, "black")

# Spider legs
t.pensize(2)
t.color("black")
for angle in [210, 240, 300, 330]:
    t.penup()
    t.goto(0, 5)
    t.setheading(angle)
    t.pendown()
    t.forward(12)

# --- BLACK WEB PATTERN ON BODY ---
t.pensize(1)
t.color("black")
# Vertical center line
t.penup()
t.goto(0, 50)
t.pendown()
t.goto(0, -55)

# Horizontal web lines on body
for y in [30, 10, -10, -30]:
    t.penup()
    t.goto(-28, y)
    t.pendown()
    t.goto(28, y)

# --- HANDS (Red gloves) ---
draw_circle(-55, 15, 10, "#E31E24")
draw_circle(55, 15, 10, "#E31E24")

# --- SPIDER WEB IN BACKGROUND ---
t.pensize(1)
t.color("white")
for i in range(-150, 151, 30):
    t.penup()
    t.goto(i, 150)
    t.pendown()
    t.goto(i, -180)
    t.penup()
    t.goto(-150, i)
    t.pendown()
    t.goto(150, i)

# --- SIGNATURE ---
t.penup()
t.goto(-60, -180)
t.color("black")
t.write("Spider-Man", font=("Arial", 16, "bold"))

turtle.done()