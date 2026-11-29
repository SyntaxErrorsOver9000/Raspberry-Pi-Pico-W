#connect to pi
import network
import time
import urequests
from machine import Pin
from lcd1602 import LCD

redPin=13
greenPin=14
bluePin=15
redLED=Pin(redPin,Pin.OUT)
greenLED=Pin(greenPin,Pin.OUT)
blueLED=Pin(bluePin,Pin.OUT)
lcd=LCD()
wLAN=network.WLAN(network.STA_IF)
wLAN.active(True)
wLAN.connect("Starlink","thankselon")

while wLAN.isconnected()==False:
    print("...Connecting")
print("Wifi is Connected")

weatherData=urequests.get("https://api.openweathermap.org/data/2.5/weather?q=Richfield,NorthCarolina&appid=e7d61e44c14ea99f0fdfa7a5ae69afc5&units=imperial").json()
print(weatherData)
Tm=time.localtime(weatherData['dt']+weatherData['timezone'])
print('Weather For '+weatherData['name']+', '+weatherData['sys']['country'])
print('Local Time: '+str(Tm[3])+':'+str(Tm[4])+('  ')+str(Tm[1])+('|')+str(Tm[2])+('|')+str(Tm[0]))
sunrise=time.localtime(weatherData['sys']['sunrise']+weatherData['timezone'])
print('Sunrise: '+str(sunrise[3])+':'+str(sunrise[4])+' am')
sunset=time.localtime(weatherData['sys']['sunset']+weatherData['timezone'])
print('Sunset: '+str(sunset[3]-12)+':'+str(sunset[4])+' pm')
print('Current Temperature: '+str(weatherData['main']['temp'])+' F')
print('Current Humidity: '+str(weatherData['main']['humidity'])+' %')
print('Barametric Pressure: '+str(weatherData['main']['pressure']*0.0009869233)+' ATM')

for i in range(len(weatherData['weather'])):
    print('Current Conditions: '+weatherData['weather'][0]['main']+', '+weatherData['weather'][0]['description'])

print('Wind Speed: '+str(weatherData['wind']['speed'])+' MPH')

myTime=time.time()

while True:
    if time.time()-myTime>300:
        weatherData=urequests.get("https://api.openweathermap.org/data/2.5/weather?q=Richfield,NorthCarolina&appid=e7d61e44c14ea99f0fdfa7a5ae69afc5&units=imperial").json()
        Tm=time.localtime(weatherData['dt']+weatherData['timezone'])
        sunrise=time.localtime(weatherData['sys']['sunrise']+weatherData['timezone'])
        sunset=time.localtime(weatherData['sys']['sunset']+weatherData['timezone'])
        myTime=time.time()
        print("New Data Read")
while True:
    if (weatherData['main']['temp'])==>50:
        redBright=0
        greenBright=0
        blueBright=65550
        redLED.duty_u16(redBright)
        greenLED.duty_u16(greenBright)
        blueLED.duty_u16(blueBright)
    if (weatherData['main']['temp'])==<51 and >79:
        redBright=0
        greenBright=65550
        blueBright=0
        redLED.duty_u16(redBright)
        greenLED.duty_u16(greenBright)
        blueLED.duty_u16(blueBright)
    if (weatherData['main']['temp'])==>80:
        redBright=65550
        greenBright=0
        blueBright=0
        redLED.duty_u16(redBright)
        greenLED.duty_u16(greenBright)
        blueLED.duty_u16(blueBright)
    lcd.clear()
    lcd.write(0,0,'Weather For ')
    lcd.write(0,1,weatherData['name']+', '+weatherData['sys']['country'])
    time.sleep(5)
    lcd.clear()
    time.sleep(.5)
    lcd.write(0,0,'Local Time: ')
    lcd.write(0,1,str(Tm[3])+':'+str(Tm[4])+('  ')+str(Tm[1])+('|')+str(Tm[2])+('|')+str(Tm[0]))
    time.sleep(5)
    lcd.clear()
    time.sleep(.5)
    lcd.write(0,0,'Sunrise: '+str(sunrise[3])+':'+str(sunrise[4])+' am')
    lcd.write(0,1,'Sunset: '+str(sunset[3]-12)+':'+str(sunset[4])+' pm')
    time.sleep(5)
    lcd.clear()
    time.sleep(.5)
    lcd.write(0,0,'Temp: '+str(weatherData['main']['temp'])+' F')
    lcd.write(0,1,'Humidity: '+str(weatherData['main']['humidity'])+' %')
    time.sleep(5)
    lcd.clear()
    time.sleep(.5)
    lcd.write(0,0,'Bar. Pressure: ')
    lcd.write(0,1,str(weatherData['main']['pressure']*0.0009869233)+' ATM')
    time.sleep(5)
    lcd.clear()
    time.sleep(.5)
    lcd.write(0,0,'Wind Speed: ')
    lcd.write(0,1,str(weatherData['wind']['speed'])+' MPH')
    time.sleep(5)
    for i in range(len(weatherData['weather'])):
        lcd.write(0,0,'Conditions: ')
        lcd.write(0,1,weatherData['weather'][0]['main']+', '+weatherData['weather'][0]['description'])
        time.sleep(5)
        lcd.clear()
        time.sleep(.5)
