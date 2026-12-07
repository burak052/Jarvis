from newsapi import NewsApiClient
import string
import random
import datetime
from voices import *
import requests
from deep_translator import GoogleTranslator
import pyjokes
import pyperclip

translator = GoogleTranslator(source='en', target='tr')

def greeting():
    hour = datetime.datetime.now().hour
    if hour >= 6 and hour < 12:
        speak("günaydın efendim!")
    elif hour >= 12 and hour < 18:
        speak("iyi günler efendim!")
    elif hour >= 18 and hour < 24:
        speak("iyi akşamlar!")
    else:
        speak("iyi geceler efendim!")

def date():
    year = int(datetime.datetime.now().year)
    month = int(datetime.datetime.now().month)
    day = int(datetime.datetime.now().day)
    month_list = {
        '1' : 'ocak',
        '2' : 'şubat',
        '3' : 'mart',
        '4' : 'nisan',
        '5' : 'mayıs',
        '6' : 'haziran',
        '7' : 'temmuz',
        '8' : 'ağustos',
        '9' : 'eylül',
        '10' : 'ekim',
        '11' : 'kasım',
        '12' : 'aralık'
        }
    speak('bugün '+day.__str__()+' '+month_list[month.__str__()]+' '+year.__str__())

    
def time():
    ho = datetime.datetime.now().hour
    mn = datetime.datetime.now().minute
    h = ho.__str__()
    m = mn.__str__()
    if mn < 10:
        m = "0"+m
    speak("saat şuanda:"+ho.__str__()+" "+m.__str__())

def wishme():
    year = int(datetime.datetime.now().year)
    month = int(datetime.datetime.now().month)
    day = int(datetime.datetime.now().day)
    month_list = {
        '1' : 'ocak',
        '2' : 'şubat',
        '3' : 'mart',
        '4' : 'nisan',
        '5' : 'mayıs',
        '6' : 'haziran',
        '7' : 'temmuz',
        '8' : 'ağustos',
        '9' : 'eylül',
        '10' : 'ekim',
        '11' : 'kasım',
        '12' : 'aralık'
        }
        
    ho = datetime.datetime.now().hour
    mn = datetime.datetime.now().minute
    h = ho.__str__()
    m = mn.__str__()
    if ho < 10:
        m = "0"+m
        
    hour = datetime.datetime.now().hour
    if hour >= 6 and hour < 12:
        greeting = "günaydın efendim!"
    elif hour >= 12 and hour < 18:
        greeting = "iyi günler efendim!"
    elif hour >= 18 and hour < 24:
        greeting = "iyi akşamlar efendim!"
    else:
        greeting = "iyi geceler efendim!"

    asis = ""
    if get_assistantType() == "Friday":
        asis = "Fıraydey"
    elif get_assistantType() == "Jarvis":
        asis = "jarvis"
    speak("hoş geldiniz efendim! bugün "+day.__str__()+' '+month_list[month.__str__()]+' '+year.__str__()+" . saat şuanda "+ho.__str__()+" "+mn.__str__()+" . "+greeting+" "+asis+" hizmetinizde")

def news():
    newsapi = NewsApiClient(api_key='61ea3a6b74804dd9b44d79489df75531')
    data = newsapi.get_top_headlines(page_size=5) 

    newsdata = data['articles']
    val = 0
    for x,y in enumerate(newsdata):
        if f'{x}{y["description"]}' != str(val)+'None':
            #print(f'{x}{y["description"]}')
            speak(f'{x}{y["description"]}')
        val = val + 1 
    
    speak("şimdilik hepsi bu, daha sonra bunu sizin için güncelleyeceğim")

def passwordgen():
    s1 = string.ascii_uppercase
    s2 = string.ascii_lowercase
    s3 = string.digits
    s4 = string.punctuation
        
    passlen = 8
    s = []
    s.extend(list(s1))
    s.extend(list(s2))
    s.extend(list(s3))
    s.extend(list(s4))

    random.shuffle(s)
    newpass = ("".join(s[0:passlen]))
    pyperclip.copy(newpass)
    #print(newpass)
    speak("şifreyi kopyaladım ve terminale aktardım efendim.")

def whatname():
    speak("benim adım "+get_asis()+". "+get_meaning()+" türkçe anlamıyla, "+get_anlami())

def weatherstatus():
    res = requests.get('https://api.openweathermap.org/data/2.5/weather?q=ankara&units=imperial&appid=2ffed89c14ec6fa6f7fa8e3f475d84cd')
    data = res.json()

    weather = data['weather'] [0] ['main']
    temperature = data['main']['temp']
    desp = data['weather'] [0] ['description']
    temperature = round(((temperature - 32) * 5/9))

    translated_text = translator.translate(desp)

    speak('hava bugün {}'.format(translated_text))
    speak('sıcaklık {} derece'.format(temperature))

def joke():
    translated_text = translator.translate(pyjokes.get_joke())
    #print(translated_text)
    speak(translated_text)
