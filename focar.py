# Ota pyydetyt kirjastot käyttöön
from machine import Pin, PWM
from time import sleep

# Moottori A
e1 = PWM(Pin(28))
m1 = Pin(27, Pin.OUT)

# Moottori B
e2 = PWM(Pin(26))
m2 = Pin(22, Pin.OUT)

e1.freq(1000)
e2.freq(1000)

#nopeus
nopeus = 50000

# Lisätään MicroPythonin tarvitsemat moduulit
from machine import Pin
from time import sleep

#Luodaan LED:in elämä
led = Pin("LED", Pin.OUT)

"""
#Esimerkki toiminta, vilkkuu 0.5s ajan ja tauko myös 0.5s
while True:
    led.on()
    sleep(0.5)
    led.off()
    sleep(0.5)
"""


#Aika liikkumiseen
eteenAika = 2.6
taakseAika = 2.6
vasenAika = 0.76
oikeaAika = 0.76

#Funktio ohjeet toiminnoille
def pysayta():
    e1.duty_u16(1)
    e2.duty_u16(1)
    sleep(1)

#Eteenpäin liikkuminen
def eteen():
    m1.value(1)
    m2.value(1)
    e1.duty_u16(nopeus)
    e2.duty_u16(nopeus)
    sleep(eteenAika)
    pysayta()

#taaksepäin liikkuminen tarvittaessa
def taakse():
    m1.value(0)
    m2.value(0)
    e1.duty_u16(nopeus)
    e2.duty_u16(nopeus)
    sleep(taakseAika)
    pysayta()

#Vasemmalle käännös
def vasen90():
    m1.value(0)
    m2.value(1)
    e1.duty_u16(nopeus)
    e2.duty_u16(nopeus)
    sleep(vasenAika)
    pysayta()

#Oikealle käännös
def oikea90():
    m1.value(1)
    m2.value(0)
    e1.duty_u16(nopeus)
    e2.duty_u16(nopeus)
    sleep(oikeaAika)
    pysayta()

