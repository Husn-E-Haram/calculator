import tkinter as tk
from calculator import calculate


# -----------------------------
# WINDOW SETTINGS
# -----------------------------

WINDOW_WIDTH = 437
WINDOW_HEIGHT = 656

BACKGROUND = "#F5F5F5"
PANEL_COLOR = "#FCFCFC"
BORDER_COLOR = "#ECB2EC"

DISPLAY_COLOR = "#F7DEF2"

PINK_BUTTON = "#F171E3"
PINK_BORDER = "#FEB CF4".replace(" ", "")
NUMBER_BUTTON = "#F7DEF2"

TEXT_COLOR = "#222222"


# -----------------------------
# CREATE WINDOW
# -----------------------------

root = tk.Tk()

root.title("Calculator")
root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
root.resizable(False, False)
root.configure(bg=BACKGROUND)


# -----------------------------
# CANVAS
# -----------------------------

canvas = tk.Canvas(
    root,
    width=WINDOW_WIDTH,
    height=WINDOW_HEIGHT,
    bg=BACKGROUND,
    highlightthickness=0
)

canvas.pack()


# -----------------------------
# ROUNDED RECTANGLE FUNCTION
# -----------------------------
def rounded_rectangle(x1, y1, x2, y2, radius, fill, outline=None, width=1):

    # Draw outer rounded shape
    canvas.create_rectangle(
        x1 + radius,
        y1,
        x2 - radius,
        y2,
        fill=outline if outline else fill,
        outline=""
    )

    canvas.create_rectangle(
        x1,
        y1 + radius,
        x2,
        y2 - radius,
        fill=outline if outline else fill,
        outline=""
    )

    canvas.create_oval(
        x1,
        y1,
        x1 + 2 * radius,
        y1 + 2 * radius,
        fill=outline if outline else fill,
        outline=""
    )

    canvas.create_oval(
        x2 - 2 * radius,
        y1,
        x2,
        y1 + 2 * radius,
        fill=outline if outline else fill,
        outline=""
    )

    canvas.create_oval(
        x1,
        y2 - 2 * radius,
        x1 + 2 * radius,
        y2,
        fill=outline if outline else fill,
        outline=""
    )

    canvas.create_oval(
        x2 - 2 * radius,
        y2 - 2 * radius,
        x2,
        y2,
        fill=outline if outline else fill,
        outline=""
    )

    # Draw inner shape to create the border
    if outline:

        inner = width

        inner_x1 = x1 + inner
        inner_y1 = y1 + inner
        inner_x2 = x2 - inner
        inner_y2 = y2 - inner

        inner_radius = max(radius - inner, 1)

        canvas.create_rectangle(
            inner_x1 + inner_radius,
            inner_y1,
            inner_x2 - inner_radius,
            inner_y2,
            fill=fill,
            outline=""
        )

        canvas.create_rectangle(
            inner_x1,
            inner_y1 + inner_radius,
            inner_x2,
            inner_y2 - inner_radius,
            fill=fill,
            outline=""
        )

        canvas.create_oval(
            inner_x1,
            inner_y1,
            inner_x1 + 2 * inner_radius,
            inner_y1 + 2 * inner_radius,
            fill=fill,
            outline=""
        )

        canvas.create_oval(
            inner_x2 - 2 * inner_radius,
            inner_y1,
            inner_x2,
            inner_y1 + 2 * inner_radius,
            fill=fill,
            outline=""
        )

        canvas.create_oval(
            inner_x1,
            inner_y2 - 2 * inner_radius,
            inner_x1 + 2 * inner_radius,
            inner_y2,
            fill=fill,
            outline=""
        )

        canvas.create_oval(
            inner_x2 - 2 * inner_radius,
            inner_y2 - 2 * inner_radius,
            inner_x2,
            inner_y2,
            fill=fill,
            outline=""
        )



# -----------------------------
# OUTER CALCULATOR BODY
# -----------------------------

rounded_rectangle(
    38, 25,
    383, 630,
    27,
    PANEL_COLOR,
    BORDER_COLOR,
    5
)


# -----------------------------
# DISPLAY
# -----------------------------

rounded_rectangle(
    62, 74,
    359, 213,
    16,
    DISPLAY_COLOR
)


display_text = canvas.create_text(
    345,
    190,
    text="",
    anchor="e",
    fill=TEXT_COLOR,
    font=("Arial", 32)
)


# -----------------------------
# VARIABLES
# -----------------------------

expression = ""


# -----------------------------
# UPDATE DISPLAY
# -----------------------------

def update_display():
    canvas.itemconfig(
        display_text,
        text=expression
    )


# -----------------------------
# CALCULATOR FUNCTIONS
# -----------------------------

def button_click(value):
    global expression

    if value == "×":
        expression += "×"

    elif value == "÷":
        expression += "÷"

    else:
        expression += value

    update_display()


def clear():
    global expression

    expression = ""
    update_display()


def calculate_result():
    global expression

    if expression == "":
        return

    result = calculate(expression)

    expression = str(result)

    update_display()


def change_sign():
    global expression

    if expression == "":
        return

    try:
        value = float(expression)

        if value.is_integer():
            expression = str(int(-value))
        else:
            expression = str(-value)

        update_display()

    except:
        pass


def percentage():
    global expression

    if expression == "":
        return

    try:
        value = float(expression)
        result = value / 100

        if result.is_integer():
            expression = str(int(result))
        else:
            expression = str(result)

        update_display()

    except:
        pass


# -----------------------------
# BUTTON CREATION
# -----------------------------

def create_button(x1, y1, x2, y2, text, command, button_type="number"):

    if button_type == "number":
        fill = NUMBER_BUTTON
        outline = PINK_BORDER

    else:
        fill = PINK_BUTTON
        outline = PINK_BUTTON

    rounded_rectangle(
        x1,
        y1,
        x2,
        y2,
        18,
        fill,
        outline,
        3
    )

    text_id = canvas.create_text(
        (x1 + x2) / 2,
        (y1 + y2) / 2,
        text=text,
        fill=TEXT_COLOR,
        font=("Arial", 23)
    )

    # Make both the button and text clickable
    canvas.tag_bind(
        text_id,
        "<Button-1>",
        lambda event: command()
    )

    # Find objects underneath the text and bind the button area
    button_items = canvas.find_overlapping(
        x1,
        y1,
        x2,
        y2
    )

    for item in button_items:
        canvas.tag_bind(
            item,
            "<Button-1>",
            lambda event: command()
        )


# -----------------------------
# ROW 1
# -----------------------------

create_button(
    51, 274, 123, 331,
    "AC",
    clear,
    "special"
)

create_button(
    133, 274, 205, 331,
    "+/-",
    change_sign,
    "special"
)

create_button(
    215, 274, 287, 331,
    "%",
    percentage,
    "special"
)

create_button(
    297, 274, 369, 331,
    "/",
    lambda: button_click("÷"),
    "operator"
)


# -----------------------------
# ROW 2
# -----------------------------

create_button(51, 340, 123, 397, "7",
              lambda: button_click("7"))

create_button(133, 340, 205, 397, "8",
              lambda: button_click("8"))

create_button(215, 340, 287, 397, "9",
              lambda: button_click("9"))

create_button(297, 340, 369, 397, "×",
              lambda: button_click("×"),
              "operator")


# -----------------------------
# ROW 3
# -----------------------------

create_button(51, 412, 123, 469, "4",
              lambda: button_click("4"))

create_button(133, 412, 205, 469, "5",
              lambda: button_click("5"))

create_button(215, 412, 287, 469, "6",
              lambda: button_click("6"))

create_button(297, 412, 369, 469, "−",
              lambda: button_click("-"),
              "operator")


# -----------------------------
# ROW 4
# -----------------------------

create_button(51, 484, 123, 541, "1",
              lambda: button_click("1"))

create_button(133, 484, 205, 541, "2",
              lambda: button_click("2"))

create_button(215, 484, 287, 541, "3",
              lambda: button_click("3"))

create_button(297, 484, 369, 541, "+",
              lambda: button_click("+"),
              "operator")


# -----------------------------
# ROW 5
# -----------------------------

create_button(
    51, 556, 205, 613,
    "0",
    lambda: button_click("0")
)

create_button(
    215, 556, 287, 613,
    ".",
    lambda: button_click(".")
)

create_button(
    297, 556, 369, 613,
    "=",
    calculate_result,
    "operator"
)


# -----------------------------
# START PROGRAM
# -----------------------------

root.mainloop()