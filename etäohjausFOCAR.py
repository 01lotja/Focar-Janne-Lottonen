#ota tarvittavat kirjastot
import network
import time
import socket
import machine
from machine import Pin, PWM
from time import sleep

#Luodaan LED:in elämä
led = Pin("LED", Pin.OUT)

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



#Wlan nimi ja salasana
SSID = "Galaxy S25 0AB0"
PASSWORD = "Maisansalo12"

#Yhdistä Wi-Fi-verkkoon
wlan = network.WLAN(network.STA_IF)
wlan.active(True)
wlan.connect(SSID, PASSWORD)

#Näytä yhdistämisen tila ja odota, että yhteys muodostuu
print("Yhdistetään Wi-Fi-verkkoon...")
while not wlan.isconnected():
    time.sleep(1)

#Kun yhteys on muodostettu, näytä IP-osoite
ip = wlan.ifconfig()[0]
print("Wi-Fi-yhteys muodostettu. IP-osoite:", ip)
led.on()

#Luo HTTP serveri/osoite
addr = socket.getaddrinfo("0.0.0.0", 80)[0][-1]
server = socket.socket()
server.bind(addr)
server.listen(1)


#Tulosta tieto kun HTTP palvelu toimii
print("HTTP palvelun toimii")

#Funktio ohjeet toiminnoille
def pysayta():
    e1.duty_u16(1)
    e2.duty_u16(1)
    sleep(1)

#Luo sääntö silmukka, joka tarkistaa lämpötilan ja kosteuden muutokset ja lähettää ne MQTT:lle
while True:
    conn, addr = server.accept()
    request = conn.recv(1024).decode()
    print("Yhteys muodostettu osoitteesta:", addr)
    print(request)
    led.off()


    if "GET /ETEENPAIN" in request:

        m1.value(1)
        m2.value(1)
        e1.duty_u16(nopeus)
        e2.duty_u16(nopeus)
        sleep(1)
        pysayta()

    if "GET /TAAKSEPAIN" in request:
        m1.value(0)
        m2.value(0)
        e1.duty_u16(nopeus)
        e2.duty_u16(nopeus)
        sleep(1)
        pysayta()

    if "GET /VASEMMALLE" in request:
        m1.value(1)
        m2.value(0)
        e1.duty_u16(nopeus)
        e2.duty_u16(nopeus)
        sleep(1)
        pysayta()

    if "GET /OIKEALLE" in request:
        m1.value(0)
        m2.value(1)
        e1.duty_u16(nopeus)
        e2.duty_u16(nopeus)
        sleep(1)
        pysayta()

    html = """
<html>
 <body>
    <h1>Pico W</h1>
    <p>IP address: """ + ip + """</p>
    <p><a href="/ETEENPAIN"><button>SIIRRY ETEENPAIN</button></a></p>
    <p><a href="/TAAKSEPAIN"><button>SIIRRY TAAKSEPAIN</button></a></p>
    <p><a href="/VASEMMALLE"><button>SIIRRY VASEMMALLE</button></a></p>
    <p><a href="/OIKEALLE"><button>SIIRRY OIKEALLE</button></a></p>
 </body>
</html>
"""
    conn.send("HTTP/1.1 200 OK\r\n")
    conn.send("Content-Type: text/html\r\n\r\n")
    conn.send(html)

    conn.close()

    led.on()