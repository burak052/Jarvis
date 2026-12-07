import smtplib, ssl
from email.message import EmailMessage
import pyautogui
import webbrowser as wb
from time import sleep
import time as tt
from voices import *
import wikipedia
import pywhatkit
import pygame
import datetime
from deep_translator import GoogleTranslator
import os
from ctypes import POINTER, cast
from comtypes import CLSCTX_ALL, CoInitialize, CoUninitialize
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

translator = GoogleTranslator(source='en', target='tr')
wikipedia.set_lang("tr")

def get_volume_interface():
    CoInitialize()  # COM başlat
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))
    currentVolume = volume.GetMasterVolumeLevelScalar()
    return volume

def sendEmail(self):
    email_list = {
    'bana' : 'burakisbakan521998@gmail.com',
    'kendime' : 'burakisbakan521998@gmail.com'
    }
    speak("kime e-mail göndermemi istiyorsunuz?")
    name = takeCommandMIC(self).lower()
    print(name)
    while True:
        if name in email_list:
            receiver = email_list[name]
            subject = get_assistantType()+" Sanal asistandan bir mailin var"
            speak("meilin konusunu söylermisiniz?")
            content = takeCommandMIC(self).lower()

            context = ssl.create_default_context()
            try:
                server = smtplib.SMTP("smtp.gmail.com",587)
                server.starttls(context=context) 
                email = EmailMessage()

                if get_assistantType() == "Friday":
                    server.login("personalaifriday@gmail.com", "sbgi sntr rwtm sslq")
                    email['From'] = "personalaifriday@gmail.com"

                elif get_assistantType() == "Jarvis":
                    server.login("personalaijarvis@gmail.com", "eogp eqim puid kesy")
                    email['From'] = "personalaijarvis@gmail.com"

                email['To'] = receiver
                email['Subject'] = subject
                email.set_content(content)
                server.send_message(email)
                server.close()
            except Exception as e:
                print(e)

            speak("e-meili gönderdim efendim")
            break
        else:
            speak("bu kişi listenizde yok, yapmamı istediğiniz başka bir işlem varmı?")
            break
        
def sendwhatsmsg(self):
    user_name = {
        'bana' : '+90 537 215 98 65',
        'validem' : '+90 537 501 90 70',
        'peder' : '+90 539 582 24 47',
        'kaşar' : '+90 507 747 70 36',
        'ali' : '+90 553 580 34 75',
        'berra' : '+90 541 502 90 70',
    }
    speak("Mesaj kimin için efendim?")
    phonennu = takeCommandMIC(self).lower()
    while True:
        if phonennu in user_name:
            phone_no = user_name[phonennu]
            speak("Mesaj neydi efendim?")
            message = takeCommandMIC(self).lower()
            wb.open('https://web.whatsapp.com/send?phone='+phone_no+'&text='+message)
            sleep(10)
            pyautogui.press('enter')
            speak("Mesajınızı gönderdim")
            break
        elif '+90' in phonennu:
            phone_no = phonennu
            speak("Mesaj neydi efendim?")
            wb.open('https://web.whatsapp.com/send?phone='+phone_no+'&text='+message)
            sleep(10)
            pyautogui.press('enter')
            sendwhatsmsg(phone_no, message)
            speak("Mesajınızı gönderdim")
            break
        else:
            speak("Böyle biri bulunamadı efendim, tekrar söylermisiniz?")
            phonennu = takeCommandMIC(self).lower()

def searchgoogle(query):
    speak("gogılda aranıyor...")
    query = query.replace("google", "")
    query = query.replace("google'da", "")
    query = query.replace("googleda", "")
    query = query.replace("ara", "")
    query = query.replace("'da", "")
    wb.get('C:/Program Files/Google/Chrome/Application/chrome.exe %s').open('https://www.google.com/search?q='+query)

def screenshot():
    name_img = tt.time()
    name_img = f'screenshots\\{name_img}.png'
    img = pyautogui.screenshot(name_img)
    img.show()
    speak("ekran görüntüsünü kaydettim efendim")

def veronica():
    os.startfile("VERONICA.bat")
    speak("veronika başlatılıyor")

def latest(query):
    query = query.replace('değişiklikleri kaydet', ' -')
    query = query.replace(get_asis(), '')

    save = open('latest.txt','a', encoding='utf-8')
    save.write(query + "\n")
    save.close()
    speak("kaydetme başarılı")

def latestspeak():
    with open("latest.txt", "rb") as dosya:
        dosya.seek(-2, 2)  # Dosyanın sonundan 2 bayt geriye git
        while dosya.read(1) != b"\n":  # Yeni satır karakterini bulana kadar geri git
            dosya.seek(-2, 1)
        son_satir = dosya.readline().decode().strip()  # Son satırı oku ve boşlukları kaldır
        speak("en son "+son_satir)

def wiki(self,query):
    query = query.replace("wikipedia", "")
    query = query.replace("ara", "")
    query = query.replace("kelimesini", "")
    query = query.replace("wikipedia'da ara", "")
    query = query.replace("wikipedia da ara", "")
    que = query
    while True:
        if que == "":
            speak("wikipediada neyi aramak istiyorsunuz?")
            query = takeCommandMIC(self).lower()
        try:
            speak("wikipedia da aranıyor..")
            result = wikipedia.summary(query,2)
            #print(result)
            speak(result)
            break
        except Exception as e:
            speak("bu bilgiyi bulamadım efendim başka bir kelime aramamı istermisiniz?")
            res = takeCommandMIC(self).lower()
            if 'evet' in res or 'isterim' in res:
                que = ""
                continue
            else:
                break

def ytsearch(self):
    speak("youtubda ne aramalıyım efendim?")
    topic = takeCommandMIC(self).lower()
    pywhatkit.playonyt(topic)

def rmbr(query):
    speak("hatırlatıcıyı kaydettim efendim")
                        
    remember = open('data.txt','w')
    remember.write(query)
    remember.close()

def stdown(sef,query):
    if 'görüşürüz' in query:
        speak("Görüşürüz efendim.")
        sef.close()
    else:
        speak("sistem kapanıyor.")
        sef.close()

def startUp():
    pygame.mixer.init()
    if get_assistantType() == "Friday":
        pygame.mixer.music.load('welcomebackfriday.mp3')
    elif get_assistantType() == "Jarvis":
        pygame.mixer.music.load('welcomebackjarvis.mp3')
    pygame.mixer.music.play()

def alarm(query):
    today = datetime.datetime.today().weekday()

    gunler = "pazartesi salı çarşamba perşembe cuma cumartesi pazar"
    aylar = "ocak şubat mart nisan mayıs haziran temmuz ağustos eylül ekim kasım aralık"

    alarm_gunu = ""
    alarm_ayı = ""
    alarm_saati = ""
    indeks = -1
    
    kelimeler = query.split()
    gun = gunler.split()
    ay = aylar.split()

    ortakgun = set(kelimeler) & set(gun)
    ortakay = set(kelimeler) & set(ay)

    if "gün sonra" in query or "gün sonraya" in query:
        speak("24 saatten uzun alarmlar için tarih belirtmelisiniz. tarih belirtip tekrar deneyin.")
        return

#saat kısmı------------------------------------------------------------------------------------------
    if "saat" in kelimeler:
        indeks = kelimeler.index("saat")
    elif "dakika" not in kelimeler:
        speak("saat belirterek tekrar deneyin.")
        return

    if "sonraya" in query or "sonra" in query:
        alarm_saati = kelimeler[indeks - 1]
        if "dakika" in kelimeler:
            alarm_saati = alarm_saati+"."+kelimeler[kelimeler.index("dakika") - 1]
        alarm_saati = alarm_saati.replace(",5", ".30")
    else:
        alarm_saati = kelimeler[indeks + 1]
        alarm_saati = alarm_saati.replace("'e", "")
        alarm_saati = alarm_saati.replace("'ye", "")
        alarm_saati = alarm_saati.replace("'ya", "")
        alarm_saati = alarm_saati.replace("'a", "")
        alarm_saati = alarm_saati.replace(".0", ".")
#----------------------------------------------------------------------------------------------------

#gün kısmı-------------------------------------------------------------------------------------------
    if "haftaya" in query:
        if ortakgun:
            for i in ortakgun:
                if gun.index(i) < today:
                    alarm_gunu = alarm_gunu + str(datetime.datetime.now().day + 7 - today + gun.index(i)) + " "
                else:
                    alarm_gunu = alarm_gunu + str(datetime.datetime.now().day + gun.index(i) - today + 7) + " "
        else:
            speak("gün belirterek tekrar deneyin.")
    else:
        if ortakgun:
            for i in ortakgun:
                if "tekrarlı" in kelimeler or "tekrar" in kelimeler or "tekrarlanan" in kelimeler or "tekrarla" in kelimeler:                  #tekrarlı alarmlar için günü weekday olarak kaydet
                    alarm_gunu = alarm_gunu + str(gun.index(i)) + " "
                else:
                    if gun.index(i) < today:
                        alarm_gunu = alarm_gunu + str(datetime.datetime.now().day + 7 - today + gun.index(i)) + " "
                    else:
                        alarm_gunu = alarm_gunu + str(datetime.datetime.now().day + gun.index(i) - today) + " "

    if "hafta içi" in query:                 #tekrarlı alarmlar için günü weekday olarak kaydet
        alarm_gunu = "0 1 2 3 4"
        repeat = "evet"

    if "hafta sonu" in query:                 #tekrarlı alarmlar için günü weekday olarak kaydet
        alarm_gunu = "5 6"
        repeat = "evet"
#----------------------------------------------------------------------------------------------------

#ay kısmı--------------------------------------------------------------------------------------------
    if ortakay:
        for i in ortakay:
            alarm_ayı = str(ay.index(i) + 1)
            alarm_gunu = kelimeler[kelimeler.index(i)-1]
#----------------------------------------------------------------------------------------------------
    repeat = "hayir"
    if "tekrarlı" in kelimeler or "tekrar" in kelimeler or "tekrarlanan" in kelimeler or "tekrarla" in kelimeler:                  #tekrarlı alarmlar için günü weekday olarak kaydet
        repeat = "evet"
    ringfile = open('alarm.txt','w')                                                                   
    ringfile.write("alarm_saati: "+alarm_saati+"\n"+"alarm_gunu: "+alarm_gunu+"\n"+"alarm_ayi: "+alarm_ayı+"\n"+"tekrar: "+repeat)
    ringfile.close()   
    
    speak("alarmı kaydettim efendim")

def alarmKontrol():
    saat_kontrol = False
    gun_kontrol = False
    ay_kontrol = False
    gun_bool = False
    ay_bool = False
    if os.stat("alarm.txt").st_size == 0:
        return

    with open("alarm.txt", "r+", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()
        dosya.seek(0)
        alarm_saati = satirlar[0].split(":")[1].strip().split()
        alarm_gunu = satirlar[1].split(":")[1].strip().split()
        alarm_ayi = satirlar[2].split(":")[1].strip().split()
        tekrar = satirlar[3].split(":")[1].strip().split()

        if str(datetime.datetime.now().hour.__str__()+'.'+datetime.datetime.now().minute.__str__()) in alarm_saati:
            saat_kontrol = True

        if alarm_gunu:
            if saat_kontrol:
                if str(datetime.datetime.now().weekday()) in alarm_gunu and "evet" in tekrar:
                    gun_kontrol = True
                elif str(datetime.datetime.now().day) in alarm_gunu:
                    gun_kontrol = True
                    if not alarm_ayi:
                        alarm_gunu.remove(str(datetime.datetime.now().day))
        else:
            gun_bool = True

        if alarm_ayi:
            if gun_kontrol:
                if str(datetime.datetime.now().month) in alarm_ayi:
                    ay_kontrol = True
        else:
            ay_bool = True 
                
        if ay_kontrol or (ay_bool and gun_kontrol) or (gun_bool and saat_kontrol) or (saat_kontrol and gun_bool and "evet" in tekrar):  #şu anda alarm çalmalımı kontrol eder
            if get_repeat() == True:
                set_repeat(False)
                pygame.mixer.init()
                if get_assistantType() == "Friday":
                    pygame.mixer.music.load('fridayalarm.mp3')
                elif get_assistantType() == "Jarvis":
                    pygame.mixer.music.load('jarvisalarm.mp3')
                pygame.mixer.music.play()
                
                if ay_kontrol:
                    dosya.truncate(0)
                if ay_bool and gun_kontrol and "hayir" in tekrar:
                    dosya.truncate(0)
                    satirlar[1] = "alarm_gunu: " + " ".join(alarm_gunu)
                    dosya.write(satirlar[0]+satirlar[1]+satirlar[2]+satirlar[3])
                if not alarm_gunu and "hayir" in tekrar:
                    dosya.truncate(0)
        else:
            set_repeat(True)

def volume_up(step=0.1):
    # Sesi artır
    volume = get_volume_interface()  # Her seferinde güncel nesne
    current = volume.GetMasterVolumeLevelScalar()
    if step == 1.0:
        new = min(1.0, 1.0)
    else:
        new = min(current + step, 1.0)
    volume.SetMasterVolumeLevelScalar(new, None)
    CoUninitialize()  # COM kapat

def volume_down(step=0.1,standart=""):
    # Sesi azalt
    volume = get_volume_interface()  # Her seferinde güncel nesne
    current = volume.GetMasterVolumeLevelScalar()
    if step == 0.0:
        new = min(0.0, 1.0)
    else:
        new = max(current - step, 0.0)
    if standart == "standart":
        new = max(0.2, 0.0)
    volume.SetMasterVolumeLevelScalar(new, None)
    CoUninitialize()  # COM kapat