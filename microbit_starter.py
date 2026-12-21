from microbit import *
import music

# ---- provided: do not edit ----
# Reads the labels the bridge page sends over USB, one per line.
uart.init(baudrate=115200)
buffer = ""
current = "nothing"

def get_label():
    global buffer, current
    data = uart.read()
    if data:
        buffer = buffer + str(data, "utf-8")
        if "\n" in buffer:
            lines = buffer.split("\n")
            current = lines[-2].strip().lower()
            buffer = lines[-1]
    return current
# ---- end provided ----

# Your part: change the label names to match YOUR classes exactly
# (lowercase, same spelling), and choose what the board does for each one.
while True:
    label = get_label()
    if label == "hand up":
        display.show(Image.HAPPY)
    elif label == "hand down":
        display.show(Image.SAD)
    elif label == "unsure":
        display.show("?")
    else:
        display.clear()
    sleep(50)
