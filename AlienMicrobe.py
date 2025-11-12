import random
import graphics
# define your function here

xval = get_width()
m_size = 10
yval = get_height()
name = "bacterium-09"
microbe_case = Circle(100)
microbe_case.set_position(xval / 2, yval / 2)
microbe_case.set_color(Color.purple)
add(microbe_case)

for i in range(1, 35):
    patternx = random.randint(-68, 68)
    patterny = random.randint(-68, 68)
    i = Circle(m_size)
    i.set_position((xval / 2) + patternx, (yval / 2) + patterny)
    i.set_color(Color.gray)
    add(i)
    label = Text(name)
    label.set_position(100, 130)
    label.set_color(Color.purple)
    label.set_font("30pt Arial")
    add(label)

print(name)