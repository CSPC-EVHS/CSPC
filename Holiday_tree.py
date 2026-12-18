import turtle


def move_to(t, x, y):
    """Move the turtle to (x, y) without drawing a line."""
    t.penup()
    t.goto(x, y)
    t.pendown()


def draw_tree(t, x=0, y=-160, tiers=3, base_width=220, tier_height=85, color="green"):
    """Draw a layered green Christmas tree centered at x with its base at y."""
    # Trunk
    trunk_w = base_width * 0.18
    trunk_h = tier_height * 0.55
    move_to(t, x - trunk_w / 2, y)
    t.fillcolor("saddlebrown")
    t.begin_fill()
    for _ in range(2):
        t.forward(trunk_w)
        t.left(90)
        t.forward(trunk_h)
        t.left(90)
    t.end_fill()

    # Green foliage tiers (bottom to top)
    current_y = y + trunk_h
    for i in range(tiers):
        scale = 1 - (i * 0.22)
        w = base_width * scale
        h = tier_height * scale

        move_to(t, x - w / 2, current_y)
        t.fillcolor(color)
        t.begin_fill()
        t.goto(x + w / 2, current_y)
        t.goto(x, current_y + h)
        t.goto(x - w / 2, current_y)
        t.end_fill()

        current_y += h * 0.62


def draw_circle_ornament(t, x, y, radius=10, color="red"):
    """Draw a circular ornament centered at (x, y)."""
    move_to(t, x, y - radius)
    t.fillcolor(color)
    t.begin_fill()
    t.circle(radius)
    t.end_fill()


def draw_square_ornament(t, x, y, size=18, color="gold"):
    """Draw a square ornament centered at (x, y)."""
    move_to(t, x - size / 2, y - size / 2)
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(4):
        t.forward(size)
        t.left(90)
    t.end_fill()


def draw_star(t, x, y, size=34, color="yellow"):
    """Draw a 5-point star centered around (x, y)."""
    move_to(t, x - size / 2, y + size * 0.15)
    t.fillcolor(color)
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()


def main():
    screen = turtle.Screen()
    screen.bgcolor("midnightblue")
    screen.title("Holiday Tree Coordinate Game")

    t = turtle.Turtle()
    t.speed(0)
    t.pencolor("black")

    # 1. Base green tree
    draw_tree(t, x=0, y=-170, tiers=3, base_width=240, tier_height=90, color="forestgreen")

    # ==========================================
    # MEMBERS: Edit coordinates & colors below!
    # ==========================================
    draw_circle_ornament(t, -55, -75, radius=11, color="crimson")
    draw_circle_ornament(t, 45, -55, radius=11, color="dodgerblue")
    draw_circle_ornament(t, -20, 15, radius=10, color="gold")

    draw_square_ornament(t, 25, -85, size=18, color="orange")
    draw_square_ornament(t, -35, -15, size=16, color="orchid")
    draw_square_ornament(t, 30, 25, size=15, color="white")

    draw_star(t, 0, 125, size=42, color="gold")

    t.hideturtle()
    turtle.done()


if __name__ == "__main__":
    main()
