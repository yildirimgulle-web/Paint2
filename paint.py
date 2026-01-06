import turtle
ekran=turtle.Screen()
ekran.bgcolor("white")
ekran.setup(1280,900)

def basla(x,y):
    kalem.goto(x,y)
    kalem.down()
def ciz(x,y):
    kalem.goto(x,y)
def bitir(x,y):
    kalem.up()
def artır():
    kalem.pensize(kalem.pensize()+10)
def azalt():
    kalem.pensize(kalem.pensize()-10)
def sil():
    kalem.clear()
def kirmizi():
    kalem.color("red")
def siyah():
    kalem.color("black")

kalem=turtle.Turtle()
kalem.pensize(5)
kalem.color("black")
kalem.shape("circle")

ekran.listen()
ekran.onclick(basla)
kalem.ondrag(ciz)
kalem.onrelease(bitir)

ekran.onkeypress(artır,"a")
ekran.onkeypress(azalt,"s")
ekran.onkeypress(sil,"c")
ekran.onkeypress(kirmizi,"r")
ekran.onkeypress(siyah,"b")
turtle.done()