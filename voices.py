import asyncio
import datetime
import os
import tempfile
import threading

import edge_tts
import pygame
import speech_recognition as sr
import clipboard

assistantType = "Jarvis"
asis = "jarvis"
meaning = "cast,a   radır veri intelıcınt sistım."
anlami = "sadece fazlasıyla akıllı bir sistem"
rpt = True

# pygame yalnızca bir kez başlatılır
pygame.init()
pygame.mixer.init()

_speak_lock = threading.Lock()


async def _generate_voice(text, voice, filename):
    communicate = edge_tts.Communicate(text, voice)
    await communicate.save(filename)

def speak(text):

    with _speak_lock:

        if assistantType == "Jarvis":
            voice = "tr-TR-AhmetNeural"
        elif assistantType == "Friday":
            voice = "tr-TR-EmelNeural"
        elif assistantType == "Edith":
            voice = "tr-TR-EmelNeural"
        elif assistantType == "Tadashi":
            voice = "tr-TR-AhmetNeural"
        else:
            voice = "tr-TR-AhmetNeural"

        tmp = tempfile.NamedTemporaryFile(
            suffix=".mp3",
            delete=False
        )

        filename = tmp.name
        tmp.close()

        try:

            asyncio.run(
                _generate_voice(
                    text,
                    voice,
                    filename
                )
            )

            pygame.mixer.music.load(filename)
            pygame.mixer.music.play()

            while pygame.mixer.music.get_busy():
                pygame.time.Clock().tick(30)

            pygame.mixer.music.stop()
            pygame.mixer.music.unload()

        finally:

            try:
                os.remove(filename)
            except:
                pass
        
def takeCommandMIC(self):
    r = sr.Recognizer()
    with sr.Microphone() as source:
        #print(assistantType+" dinlemede...")
        self.command_received.emit(assistantType+" dinlemede...")
        r.pause_threshold = 0.5
        audio = r.listen(source)
    try:
        #print("Tanımlanıyor...")
        self.command_received.emit("Tanımlanıyor...")
        query = r.recognize_google(audio, language="tr-TR")

    except Exception as e:
        print(e)
        return "None"

    
    query = query.replace('ferdi', 'fıraydey')
    query = query.replace('freddy', 'fıraydey')
    query = query.replace('friday', 'fıraydey')
    query = query.replace('fahriye', 'fıraydey')
    query = query.replace('radyo', 'fıraydey')
    query = query.replace('carvis', 'jarvis')
    query = query.replace('Carvis', 'jarvis')
    query = query.replace('Jarvis', 'jarvis')
    query = query.replace('jaris', 'jarvis')
    query = query.replace('caris', 'jarvis')
    return query

def text2speech():
    text = clipboard.paste()
    speak(text)
    
def set_assistantType(new_voice):
    global assistantType
    global asis
    global meaning
    global anlami
    assistantType = new_voice
    
    if assistantType == "Friday":
        asis = "Fıraydey"
        meaning = "fiimeyıl repleysmınt intelıcınt dijital asistınt yuuth."
        anlami = "Akıllı genç kadın yedek dijital asistan"
    elif assistantType == "Jarvis":
        asis = "jarvis"
        meaning = "cast,a   radır veri intelıcınt sistım."
        anlami = "sadece fazlasıyla akıllı bir sistem"
    elif assistantType == "Edith":
        asis = "edith"
        meaning = "evın deth, ayem dı hero."
        anlami = "ölmüş olsamda kahramânım"
    elif assistantType == "Tadashi":
        asis = "tadashi"
        meaning = "cast,a   radır veri intelıcınt sistım."
        anlami = "sadece fazlasıyla akıllı bir sistem"

def get_assistantType():
    return assistantType

def get_asis():
    return asis

def get_meaning():
    return meaning

def get_anlami():
    return anlami

def set_repeat(rp):
    global rpt
    rpt = rp

def get_repeat():
    return rpt