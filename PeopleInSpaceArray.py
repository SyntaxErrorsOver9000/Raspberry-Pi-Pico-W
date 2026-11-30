import network
import time
import urequests

wLAN=network.WLAN(network.STA_IF)
wLAN.active(True)
wLAN.connect('Starlink','thankselon')

while wLAN.isconnected==False:
    print("...Connecting...")
print("Wifi Connected")
print("Greetings Eartlings, these are the humans that are in space: ")
astronauts=urequests.get("http://api.open-notify.org/astros.json").json()
print()
print(len(astronauts['people']))

for i in range(len(astronauts['people'])):
    print(astronauts['people'][i]['name']+" is Riding the "+astronauts['people'][i]['craft'])
