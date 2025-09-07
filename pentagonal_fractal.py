import turtle

# Function to draw a pentagon
def draw_pentagon(t, size):
    for _ in range(5):
        t.forward(size)
        t.right(72)

# Recursive function to draw the pentagonal fractal
def pentagonal_fractal(t, size, depth):
    if depth == 0:
        return
    draw_pentagon(t, size)
    # Move to each vertex and draw smaller pentagons
    for _ in range(5):
        t.forward(size)
        t.right(72)
        # Save current position and heading
        pos = t.position()
        heading = t.heading()
        # Draw smaller fractal at this vertex
        pentagonal_fractal(t, size * 0.4, depth - 1)
        # Return to original position and heading
        t.setposition(pos)
        t.setheading(heading)

# Main function
def main():
    screen = turtle.Screen()
    screen.bgcolor("black")
    t = turtle.Turtle()
    t.speed(0)  # Fastest speed
    t.color("white")
    t.penup()
    t.goto(0, 0)
    t.pendown()
    # Start drawing the fractal with initial size and depth
    pentagonal_fractal(t, 100, 4)  # Depth 4 for testing
    screen.mainloop()

if __name__ == "__main__":
    main()
