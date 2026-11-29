#find a live data set, json file
#stock prices, news, earthquakes, gas prices
import network
import time
import urequests

wLAN=network.WLAN(network.STA_IF)
wLAN.active(True)
wLAN.connect('Starlink','thankselon')

while wLAN.isconnected()==False:
    print("...Connecting...")
print("Wifi Connected")
print("World Countries: ")
response=urequests.get("http://country.io/names.json")
countries=response.json()
response.close()
print(response)
#print(len(languages['name']))

#for i in range(len(astronauts['people'])):
  #  print(astronauts['people'][i]['name']+" is Riding the "+astronauts['people'][i]['craft'])
    
