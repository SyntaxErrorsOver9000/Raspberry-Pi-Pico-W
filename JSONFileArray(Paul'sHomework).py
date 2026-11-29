#connect to pi
import network
import time
import urequests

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
