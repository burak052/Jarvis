from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QWidget, QDesktopWidget
from PyQt5.QtCore import Qt, QPoint, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QMovie, QPixmap, QTransform
import sys
import datetime
import os
import random
import pygame
from voices import *
from chatting import *
from pcusing import *
from light import AlwaysOnTopDot

class Worker(QThread):
    command_received = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        startUp()

    def run(self):
        uyku = False

        while 1:
            query = takeCommandMIC(self).lower()
            print(query)

            # Algılanan komutu ana arayüze sinyal ile gönderiyoruz
            self.command_received.emit(query)

            if 'uyan' in query or 'wake up' in query:
                if get_assistantType() == "Jarvis":
                    speak("Jarvis aktif!")
                if get_assistantType() == "Friday":
                    speak("fıraydey aktif!")
                if get_assistantType() == "Edith":
                    speak("edit aktif!")
                if get_assistantType() == "Tadashi":
                    speak("tadashi aktif!")
                uyku = False

            if 'babacık döndü' == query:
                speak("Tekrar hoş geldiniz efendim, sizin için yapabileceğim bir şey var mı?")
                uyku = False

            if uyku == False:
                # komutları buraya ekleyebilirsiniz
                if 'değişiklikleri kaydet' in query:
                    latest(query)

                elif 'orada mısın' in query or 'burada mısın' in query:
                    speak("Evet efendim")

                elif 'veronika çalıştır' in query or 'veronika başlat' in query or 'veronica çalıştır' in query or 'veronica başlat' in query or 'veronika' in query or 'veronica' in query:
                    if 'başlat' in query or 'çalıştır' in query:
                        veronica()

                elif 'fıraydey' == query or 'friday' == query:
                    if get_assistantType() == "Jarvis":
                        speak("ben jarvis efendim.")
                    elif ('fıraydey' == query or 'friday' == query) and get_assistantType() == "Friday":
                        options = ["Dinliyorum efendim?", "Evet efendim?", "efendim?"]
                        speak(random.choice(options))

                elif 'jarvis' == query:
                    if get_assistantType() == "Friday":
                        speak("ben fıraydey efendim.")
                    elif 'jarvis' == query and get_assistantType() == "Jarvis":
                        options = ["Dinliyorum efendim?", "Evet efendim?", "efendim?"]
                        speak(random.choice(options))

                elif 'adın ne' in query or 'ismin ne' in query:
                    whatname()

                elif 'saat kaç' in query:
                    time()

                elif 'bugünün tarihi' in query or 'bugün günlerden' in query:
                    date()
                
                elif 'e-mail yolla' in query or 'e-mail gönder' in query:
                    sendEmail(self)

                elif 'mesaj gönder' in query or 'mesajı gönder' in query:
                    sendwhatsmsg(self)

                elif "wikipedia'da" in query or 'wikipedia' in query:
                    wiki(self,query)

                elif 'google' in query or 'googleda' in query:
                    searchgoogle(query)

                elif 'youtube' in query or "youtube'da" in query:
                    ytsearch(self)

                elif 'hava' in query:
                    weatherstatus()

                elif 'haberler' in query or 'haberleri' in query or 'haberlerini' in query:
                    news()

                elif 'aptal' in query or 'salak' in query or 'gerizekalı' in query or 'özürlü' in query or 'aptalmısın' in query or 'salakmısın' in query or 'gerizekalımısın' in query or 'özürlümüsün' in query:
                    speak("afedersiniz, istemeden bir yanlışmı yaptım efendim?")

                elif 'kopyaladığım yazıyı oku' in query:
                    text2speech()
        
                elif 'belgelerimi' in query or 'belgelerim' in query:
                    os.system('explorer C:{}'.format(query.replace('Open', '')))

                elif 'şaka' in query or 'espri' in query or 'espiri' in query:
                    joke()
                        
                elif 'ekran görüntüsü' in query or "screenshot" in query:
                    screenshot()

                elif 'hatırlat' in query:
                    rmbr(query)
                    
                elif 'bir şey biliyor musun' in query:
                    speak("efendim "+open('data.txt','r').read()+" demiştiniz")

                elif 'alarm kur' in query:
                    alarm(query)

                elif 'şifre oluştur' in query or 'şifre üret' in query:
                    passwordgen()

                elif 'dinleme modu' in query:
                    speak("anlaşıldı, dinlemedeyim efendim!")
                    
                elif 'rapor ver' in query or ' raporunu ver' in query:
                    wishme() 

                elif 'sesi' in query and 'arttır' in query and ('biraz' in query or 'birazcık' in query):
                    volume_up() 

                elif 'sesi' in query and 'azalt' in query and ('biraz' in query or 'birazcık' in query):
                    volume_down()

                elif 'sesi arttır' in query:
                    volume_up(0.2) 

                elif 'sesi azalt' in query:
                    volume_down(0.2)

                elif 'sesi çok arttır' in query:
                    volume_up(0.3) 

                elif 'sesi çok azalt' in query:
                    volume_down(0.3)

                elif 'sesi' in query and 'maksimum' in query:
                    volume_up(1.0)

                elif 'sesi kapat' in query:
                    volume_down(0.0)

                elif 'sesi' in query and ('standart' in query or 'normal' in query):
                    volume_down(0.0,standart="standart")

                elif 'son yaptığım değişikliği' in query or 'son yapılan değişikliği' in query or 'en son neler' in query:
                    latestspeak()

                elif 'uyku zamanı' in query or 'uyku modu' in query or 'uyu' in query:
                    speak("uyku modu aktif~")
                    uyku = True

            if 'şimdilik hepsi bu' in query or 'hizmetinden memnun kaldım' in query or 'görüşürüz' in query or 'bay bay' in query:
                stdown(self,query)

            if 'shut down' == query:
                os.system("shutdown /s /t 0")

            if 'sistemi resetle' == query:
                os.system("shutdown /r /t 0")

            if ('sistem' in query or 'bilgisayar' in query) and 'uyku' in query and 'modu' in query:
                os.system("rundll32.exe powrprof.dll,SetSuspendState 0,1,0")

            if ('sistem' in query or 'ekran' in query or 'bilgisayar' in query) and 'kilitle' in query:
                os.system("rundll32.exe user32.dll,LockWorkStation")

                    
            alarmKontrol()


class UI(QMainWindow):
    def __init__(self):
        super().__init__()
        screen = QDesktopWidget().screenGeometry()
        # Başlığı ve çerçeveyi kaldırıyoruz
        self.gif_label = QLabel(self)
        self.setWindowFlags(Qt.FramelessWindowHint)
        
        # Pencerenin arka planını transparan yapıyoruz
        self.setAttribute(Qt.WA_TranslucentBackground)

        # Pencere boyutu
        self.setGeometry(0, 0, screen.width(), screen.height())
        
        # Arka plan label'ı (pencereyle aynı boyutta)
        #self.background_label = QLabel(self)
        #self.background_label.setGeometry(0, 0, screen.width(), screen.height())
        #self.background_label.setStyleSheet("background-color: rgba(0, 0, 0, 1);")
        #self.background_label.lower()  # Diğer widgetların arkasına yerleştiriyoruz

        # Özel başlık çubuğu
        self.title_bar = QWidget(self)
        self.title_bar.setGeometry(0, 0, screen.width(), 40)
        self.title_bar.setStyleSheet("background-color: rgba(0, 0, 0, 0.1);") 

        # Başlık etiketi
        self.title_label = QLabel("(J.A.R.V.I.S.) Just A Rather Very Intelligent System", self.title_bar)
        self.title_label.setStyleSheet("color: #00ffff; font-size: 18px; padding-left: 10px; background-color: rgba(0, 0, 0, 0.1);")
        self.title_label.setGeometry(10, 5, screen.width(), 30)

        # minimize butonu
        self.minimize_button = QPushButton("-", self.title_bar)
        self.minimize_button.setGeometry(screen.width()-60, 0, 30, 30)        
        self.minimize_button.setStyleSheet("""
            QPushButton {
                color: #00ffff;
                border: none;
                font-size: 18px;
                border: 1px solid #00ffff;
                border-radius:2px;
            }
            QPushButton:hover {
                background-color: #00ffff;
                color: black;
            }
        """)
        self.minimize_button.clicked.connect(self.showMinimized)

        # Kapatma butonu
        self.close_button = QPushButton("X", self.title_bar)
        self.close_button.setGeometry(screen.width()-30, 0, 30, 30)
        self.close_button.setStyleSheet("""
            QPushButton {
                color: #00ffff;
                border: none;
                font-size: 18px;
                border: 1px solid #00ffff;
                border-radius:2px;
            }
            QPushButton:hover {
                background-color: #00ffff;
                color: black;
            }
        """)
        self.close_button.clicked.connect(self.close)
        
        # Etiket ekleniyor
        self.label = QLabel("Welcome back boss!", self)
        self.label.setGeometry(int(screen.width()/2)-200, 0, 400, 100)
        self.label.setWordWrap(True)
        self.label.setStyleSheet("""
            color: #00ffff;
            font-size: 15px;
            font-weight: bold;
            background-color: rgba(0, 0, 0, 0.6);
            border-radius: 10px;
        """)
 
 
        i = 1
        j_label = ""
        pixmap = ""
        img_file = ""
        angle = ""
        while True:
            if i < 7:
                setattr(self, "jarvis" + str(i) + "_label", QLabel(self))
                getattr(self, "jarvis" + str(i) + "_label").setGeometry(int(screen.width()/2)-425, int(screen.height()/2)-425, 850, 850)
                setattr(self, "jarvis_pixmap"+ str(i), QPixmap("images/indir" + str(i)).scaled(850, 850, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                getattr(self, "jarvis" + str(i) + "_label").setPixmap(getattr(self, "jarvis_pixmap"+ str(i)))
                getattr(self, "jarvis" + str(i) + "_label").setAlignment(Qt.AlignCenter)
                setattr(self, "jarvis_angle" + str(i), 0)
            if i < 6:
                setattr(self, "edith" + str(i) + "_label", QLabel(self))
                getattr(self, "edith" + str(i) + "_label").setGeometry(int(screen.width()/2)-425, int(screen.height()/2)-425, 850, 850)
                setattr(self, "edith_pixmap"+ str(i), QPixmap("images/edith_anim" + str(i)).scaled(850, 850, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                getattr(self, "edith" + str(i) + "_label").setPixmap(getattr(self, "edith_pixmap"+ str(i)))
                getattr(self, "edith" + str(i) + "_label").setAlignment(Qt.AlignCenter)
                setattr(self, "edith_angle" + str(i), 0)
                getattr(self, "edith" + str(i) + "_label").setVisible(False)
            if i < 6:
                setattr(self, "tadashi" + str(i) + "_label", QLabel(self))
                getattr(self, "tadashi" + str(i) + "_label").setGeometry(int(screen.width()/2)-425, int(screen.height()/2)-425, 850, 850)
                setattr(self, "tadashi_pixmap"+ str(i), QPixmap("images/tadashi_anim" + str(i)).scaled(850, 850, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                getattr(self, "tadashi" + str(i) + "_label").setPixmap(getattr(self, "tadashi_pixmap"+ str(i)))
                getattr(self, "tadashi" + str(i) + "_label").setAlignment(Qt.AlignCenter)
                setattr(self, "tadashi_angle" + str(i), 0)
                getattr(self, "tadashi" + str(i) + "_label").setVisible(False)
            if i < 6:
                setattr(self, "friday" + str(i) + "_label", QLabel(self))
                getattr(self, "friday" + str(i) + "_label").setGeometry(int(screen.width()/2)-425, int(screen.height()/2)-425, 850, 850)
                setattr(self, "friday_pixmap"+ str(i), QPixmap("images/friday_anim" + str(i)).scaled(850, 850, Qt.KeepAspectRatio, Qt.SmoothTransformation))
                getattr(self, "friday" + str(i) + "_label").setPixmap(getattr(self, "friday_pixmap"+ str(i)))
                getattr(self, "friday" + str(i) + "_label").setAlignment(Qt.AlignCenter)
                setattr(self, "friday_angle" + str(i), 0)
                getattr(self, "friday" + str(i) + "_label").setVisible(False)
            else:
                break
            i = i + 1

        # Animasyon için gerekli değişkenler
        self.timer = QTimer()
        i = 1
        while True:
            if i < 6:
                rotjar = "rotate_jarvis" + str(i)
                self.timer.timeout.connect(getattr(self, rotjar))
            else:
                break
            i = i + 1
        self.timer.start(16)  # ~60 FPS (1000 ms / 60 = 16.6 ms)
        


        # Buton ekleniyor
        self.button = QPushButton("", self)
        self.button.setGeometry(0, 200, 100, 53)
        self.button.setStyleSheet("""
            QPushButton {
                background-image: url('images/friday_button.png');
                background-repeat: no-repeat;
                background-position: center;
                background-color: rgba(0, 0, 0, 0);
            }

            QPushButton:hover {
                
            }
        """)
        self.button.clicked.connect(self.start_action)

                # İkinci butonu ekliyoruz
        self.second_button = QPushButton("", self)
        self.second_button.setGeometry(0, 260, 100, 53)  # Konum ve boyut
        self.second_button.setStyleSheet("""
            QPushButton {
                background-image: url('images/jarvis_button.png');
                background-repeat: no-repeat;
                background-position: center;
                background-color: rgba(0, 0, 0, 0);
            }

            QPushButton:hover {
                
            }
        """)
        self.second_button.clicked.connect(self.second_action)

                # üçüncü butonu ekliyoruz
        self.third_button = QPushButton("", self)
        self.third_button.setGeometry(0, 320, 100, 53)  # Konum ve boyut
        self.third_button.setStyleSheet("""
            QPushButton {
                background-image: url('images/edith_button.png');
                background-repeat: no-repeat;
                background-position: center;
                background-color: rgba(0, 0, 0, 0);
            }

            QPushButton:hover {
                
            }
        """)
        self.third_button.clicked.connect(self.third_action)

        self.fourth_button = QPushButton("", self)
        self.fourth_button.setGeometry(0, 380, 100, 53)  # Konum ve boyut
        self.fourth_button.setStyleSheet("""
            QPushButton {
                background-image: url('images/tadashi_button.png');
                background-repeat: no-repeat;
                background-position: center;
                background-color: rgba(0, 0, 0, 0);
            }

            QPushButton:hover {
                
            }
        """)
        self.fourth_button.clicked.connect(self.fourth_action)

        # Pencereyi sürüklemek için gerekli değişkenler
        self.drag_pos = QPoint()

        # worker oluştur
        self.worker = Worker()
        self.worker.command_received.connect(self.process_command)
        self.worker.start()
    

    def process_command(self, command):
        self.label.setText(f"User: {command}")

        # Sesli komutla asistan değiştirme işlemleri
        if ('fıraydey' in command or 'friday' in command or "fıraydey'i" in command) and ('aktif et' in command or 'çalıştır' in command or 'başlat' in command):
            self.start_action()
        elif ("jarvis'i" in command or 'jarvisi' in command or 'jarvis' in command) and ('aktif et' in command or 'çalıştır' in command or 'başlat' in command):
            self.second_action()
        elif ('editi' in command or "elif'i" in command) and ('aktif et' in command or 'çalıştır' in command or 'başlat' in command):
            self.third_action()
        elif ('tadashiyi' in command or 'tadaşiyi' in command or 'tada şeyi' in command or 'dadaş iyi' in command or 'tedaş iyi' in command or 'talas iyi' in command) and ('aktif et' in command or 'çalıştır' in command or 'başlat' in command):
            self.fourth_action()

        if "dinlemede..." in command:
            self.green_dot = AlwaysOnTopDot()
            print(command)
        else:
            self.green_dot = None

    # Fare basıldığında konumu kaydetme
    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.drag_pos = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
    

    # Buton işlevi
    def start_action(self):
        speak("Fıraydey başlatılıyor.")
        set_assistantType("Friday")
        self.title_label.setText("(F.R.I.D.A.Y.) Female Replacement Intelligent Digital Assistant Youth")
        self.label.setText("Friday is active now!")
        self.label.setStyleSheet("""
            color: #00ff00;
            font-size: 15px;
            font-weight: bold;
            background-color: rgba(0, 255, 0, 0.1);
            border-radius: 10px;
        """)
        self.jarvis1_label.setVisible(False)
        self.jarvis2_label.setVisible(False)
        self.jarvis3_label.setVisible(False)
        self.jarvis4_label.setVisible(False)
        self.jarvis5_label.setVisible(False)
        self.jarvis6_label.setVisible(False)
        self.friday1_label.setVisible(True)
        self.friday2_label.setVisible(True)
        self.friday3_label.setVisible(True)
        self.friday4_label.setVisible(True)
        self.friday5_label.setVisible(True)
        self.edith1_label.setVisible(False)
        self.edith2_label.setVisible(False)
        self.edith3_label.setVisible(False)
        self.edith4_label.setVisible(False)
        self.edith5_label.setVisible(False)   
        self.tadashi1_label.setVisible(False)
        self.tadashi2_label.setVisible(False)
        self.tadashi3_label.setVisible(False)
        self.tadashi4_label.setVisible(False)
        self.tadashi5_label.setVisible(False)    
        self.timer = QTimer()
        i = 1
        while True:
            if i < 5:
                rotfri = "rotate_friday" + str(i)
                self.timer.timeout.connect(getattr(self, rotfri))
            else:
                break
            i = i + 1
        self.timer.start(16)  # ~60 FPS (1000 ms / 60 = 16.6 ms)

    
    def second_action(self):
        speak("jarvis başlatılıyor.")
        set_assistantType("Jarvis")
        self.title_label.setText("(J.A.R.V.I.S.) Just A Rather Very Intelligent System")
        self.label.setText("Jarvis is active now!")
        self.label.setStyleSheet("""
            color: #00ffff;
            font-size: 15px;
            font-weight: bold;
            background-color: rgba(255, 87, 34, 0.1);
            border-radius: 10px;
        """)
        self.jarvis1_label.setVisible(True)
        self.jarvis2_label.setVisible(True)
        self.jarvis3_label.setVisible(True)
        self.jarvis4_label.setVisible(True)
        self.jarvis5_label.setVisible(True)
        self.jarvis6_label.setVisible(True)
        self.friday1_label.setVisible(False)
        self.friday2_label.setVisible(False)
        self.friday3_label.setVisible(False)
        self.friday4_label.setVisible(False)
        self.friday5_label.setVisible(False)     
        self.edith1_label.setVisible(False)
        self.edith2_label.setVisible(False)
        self.edith3_label.setVisible(False)
        self.edith4_label.setVisible(False)
        self.edith5_label.setVisible(False)  
        self.tadashi1_label.setVisible(False)
        self.tadashi2_label.setVisible(False)
        self.tadashi3_label.setVisible(False)
        self.tadashi4_label.setVisible(False)
        self.tadashi5_label.setVisible(False)        
        self.timer = QTimer()
        i = 1
        while True:
            if i < 6:
                rotjar = "rotate_jarvis" + str(i)
                self.timer.timeout.connect(getattr(self, rotjar))
            else:
                break
            i = i + 1
        self.timer.start(16)  # ~60 FPS (1000 ms / 60 = 16.6 ms)
        
    def third_action(self):
        speak("edit başlatılıyor.")
        set_assistantType("Edith")
        self.title_label.setText("(E.D.I.T.H.) Even Dead I'm The Hero")
        self.label.setText("Edith is active now!")
        self.label.setStyleSheet("""
            color: #00ffff;
            font-size: 15px;
            font-weight: bold;
            background-color: rgba(255, 87, 34, 0.1);
            border-radius: 10px;
        """)
        self.jarvis1_label.setVisible(False)
        self.jarvis2_label.setVisible(False)
        self.jarvis3_label.setVisible(False)
        self.jarvis4_label.setVisible(False)
        self.jarvis5_label.setVisible(False)
        self.jarvis6_label.setVisible(False)
        self.friday1_label.setVisible(False)
        self.friday2_label.setVisible(False)
        self.friday3_label.setVisible(False)
        self.friday4_label.setVisible(False)
        self.friday5_label.setVisible(False)     
        self.edith1_label.setVisible(True)
        self.edith2_label.setVisible(True)
        self.edith3_label.setVisible(True)
        self.edith4_label.setVisible(True)
        self.edith5_label.setVisible(True)    
        self.tadashi1_label.setVisible(False)
        self.tadashi2_label.setVisible(False)
        self.tadashi3_label.setVisible(False)
        self.tadashi4_label.setVisible(False)
        self.tadashi5_label.setVisible(False)   
        self.timer = QTimer()
        i = 1
        while True:
            if i < 5:
                rotjar = "rotate_edith" + str(i)
                self.timer.timeout.connect(getattr(self, rotjar))
            else:
                break
            i = i + 1
        self.timer.start(16)  # ~60 FPS (1000 ms / 60 = 16.6 ms)

    def fourth_action(self):
        speak("tadaşi başlatılıyor.")
        set_assistantType("Tadashi")
        self.title_label.setText("(T.A.D.A.S.H.I.)")
        self.label.setText("Tadashi is not ready")
        self.label.setStyleSheet("""
            color: #00ffff;
            font-size: 15px;
            font-weight: bold;
            background-color: rgba(255, 87, 34, 0.1);
            border-radius: 10px;
        """)
        self.jarvis1_label.setVisible(False)
        self.jarvis2_label.setVisible(False)
        self.jarvis3_label.setVisible(False)
        self.jarvis4_label.setVisible(False)
        self.jarvis5_label.setVisible(False)
        self.jarvis6_label.setVisible(False)
        self.edith1_label.setVisible(False)
        self.edith2_label.setVisible(False)
        self.edith3_label.setVisible(False)
        self.edith4_label.setVisible(False)
        self.edith5_label.setVisible(False)    
        self.friday1_label.setVisible(False)
        self.friday2_label.setVisible(False)
        self.friday3_label.setVisible(False)
        self.friday4_label.setVisible(False)
        self.friday5_label.setVisible(False)    
        self.tadashi1_label.setVisible(True)
        self.tadashi2_label.setVisible(True)
        self.tadashi3_label.setVisible(True)
        self.tadashi4_label.setVisible(True)
        self.tadashi5_label.setVisible(True)   
        self.timer = QTimer()
        i = 1
        while True:
            if i < 5:
                rotjar = "rotate_tadashi" + str(i)
                self.timer.timeout.connect(getattr(self, rotjar))
            else:
                break
            i = i + 1
        self.timer.start(16)  # ~60 FPS (1000 ms / 60 = 16.6 ms)
#-----------------------------------------------------------jarvis---------------------------------------------------------------------------------------------------------------------------
    def rotate_jarvis1(self):
        self.jarvis_angle1 = (self.jarvis_angle1 - 1) % 360  
        jarvis_transform1 = QTransform().rotate(self.jarvis_angle1)
        jarvis_rotated_pixmap1 = self.jarvis_pixmap1.transformed(jarvis_transform1, Qt.SmoothTransformation)
        self.jarvis1_label.setPixmap(jarvis_rotated_pixmap1)

    def rotate_jarvis2(self):
        self.jarvis_angle2 = (self.jarvis_angle2 - 0.5) % 360  
        jarvis_transform2 = QTransform().rotate(self.jarvis_angle2)
        jarvis_rotated_pixmap2 = self.jarvis_pixmap2.transformed(jarvis_transform2, Qt.SmoothTransformation)
        self.jarvis2_label.setPixmap(jarvis_rotated_pixmap2)

    def rotate_jarvis3(self):
        self.jarvis_angle3 = (self.jarvis_angle3 + 0.5) % 360  
        jarvis_transform3 = QTransform().rotate(self.jarvis_angle3)
        jarvis_rotated_pixmap3 = self.jarvis_pixmap3.transformed(jarvis_transform3, Qt.SmoothTransformation)
        self.jarvis3_label.setPixmap(jarvis_rotated_pixmap3)

    def rotate_jarvis4(self):
        self.jarvis_angle4 = (self.jarvis_angle4 - 0.5) % 360  
        jarvis_transform4 = QTransform().rotate(self.jarvis_angle4)
        jarvis_rotated_pixmap4 = self.jarvis_pixmap4.transformed(jarvis_transform4, Qt.SmoothTransformation)
        self.jarvis4_label.setPixmap(jarvis_rotated_pixmap4)

    def rotate_jarvis5(self):
        self.jarvis_angle5 = (self.jarvis_angle5 + 0.5) % 360  
        jarvis_transform5 = QTransform().rotate(self.jarvis_angle5)
        jarvis_rotated_pixmap5 = self.jarvis_pixmap5.transformed(jarvis_transform5, Qt.SmoothTransformation)
        self.jarvis5_label.setPixmap(jarvis_rotated_pixmap5)

#-----------------------------------------------------------friday---------------------------------------------------------------------------------------------------------------------------
    def rotate_friday1(self):
        self.friday_angle1 = (self.friday_angle1 - 1) % 360  
        friday_transform1 = QTransform().rotate(self.friday_angle1)
        friday_rotated_pixmap1 = self.friday_pixmap1.transformed(friday_transform1, Qt.SmoothTransformation)
        self.friday1_label.setPixmap(friday_rotated_pixmap1)

    def rotate_friday2(self):
        self.friday_angle2 = (self.friday_angle2 + 0.5) % 360  
        friday_transform2 = QTransform().rotate(self.friday_angle2)
        friday_rotated_pixmap2 = self.friday_pixmap2.transformed(friday_transform2, Qt.SmoothTransformation)
        self.friday2_label.setPixmap(friday_rotated_pixmap2)

    def rotate_friday3(self):
        self.friday_angle3 = (self.friday_angle3 - 0.5) % 360  
        friday_transform3 = QTransform().rotate(self.friday_angle3)
        friday_rotated_pixmap3 = self.friday_pixmap3.transformed(friday_transform3, Qt.SmoothTransformation)
        self.friday3_label.setPixmap(friday_rotated_pixmap3)

    def rotate_friday4(self):
        self.friday_angle4 = (self.friday_angle4 + 0.5) % 360  
        friday_transform4 = QTransform().rotate(self.friday_angle4)
        friday_rotated_pixmap4 = self.friday_pixmap4.transformed(friday_transform4, Qt.SmoothTransformation)
        self.friday4_label.setPixmap(friday_rotated_pixmap4)

#-----------------------------------------------------------edith---------------------------------------------------------------------------------------------------------------------------
    def rotate_edith1(self):
        self.edith_angle1 = (self.edith_angle1 - 1) % 360  
        edith_transform1 = QTransform().rotate(self.edith_angle1)
        edith_rotated_pixmap1 = self.edith_pixmap1.transformed(edith_transform1, Qt.SmoothTransformation)
        self.edith1_label.setPixmap(edith_rotated_pixmap1)

    def rotate_edith2(self):
        self.edith_angle2 = (self.edith_angle2 + 0.5) % 360  
        edith_transform2 = QTransform().rotate(self.edith_angle2)
        edith_rotated_pixmap2 = self.edith_pixmap2.transformed(edith_transform2, Qt.SmoothTransformation)
        self.edith2_label.setPixmap(edith_rotated_pixmap2)

    def rotate_edith3(self):
        self.edith_angle3 = (self.edith_angle3 - 0.5) % 360  
        edith_transform3 = QTransform().rotate(self.edith_angle3)
        edith_rotated_pixmap3 = self.edith_pixmap3.transformed(edith_transform3, Qt.SmoothTransformation)
        self.edith3_label.setPixmap(edith_rotated_pixmap3)

    def rotate_edith4(self):
        self.edith_angle4 = (self.edith_angle4 + 0.5) % 360  
        edith_transform4 = QTransform().rotate(self.edith_angle4)
        edith_rotated_pixmap4 = self.edith_pixmap4.transformed(edith_transform4, Qt.SmoothTransformation)
        self.edith4_label.setPixmap(edith_rotated_pixmap4)

#-----------------------------------------------------------tadashi---------------------------------------------------------------------------------------------------------------------------
    def rotate_tadashi1(self):
        self.tadashi_angle1 = (self.tadashi_angle1 - 1) % 360  
        tadashi_transform1 = QTransform().rotate(self.tadashi_angle1)
        tadashi_rotated_pixmap1 = self.tadashi_pixmap1.transformed(tadashi_transform1, Qt.SmoothTransformation)
        self.tadashi1_label.setPixmap(tadashi_rotated_pixmap1)

    def rotate_tadashi2(self):
        self.tadashi_angle2 = (self.tadashi_angle2 + 0.5) % 360  
        tadashi_transform2 = QTransform().rotate(self.tadashi_angle2)
        tadashi_rotated_pixmap2 = self.tadashi_pixmap2.transformed(tadashi_transform2, Qt.SmoothTransformation)
        self.tadashi2_label.setPixmap(tadashi_rotated_pixmap2)

    def rotate_tadashi3(self):
        self.tadashi_angle3 = (self.tadashi_angle3 - 0.5) % 360  
        tadashi_transform3 = QTransform().rotate(self.tadashi_angle3)
        tadashi_rotated_pixmap3 = self.tadashi_pixmap3.transformed(tadashi_transform3, Qt.SmoothTransformation)
        self.tadashi3_label.setPixmap(tadashi_rotated_pixmap3)

    def rotate_tadashi4(self):
        self.tadashi_angle4 = (self.tadashi_angle4 + 0.5) % 360  
        tadashi_transform4 = QTransform().rotate(self.tadashi_angle4)
        tadashi_rotated_pixmap4 = self.tadashi_pixmap4.transformed(tadashi_transform4, Qt.SmoothTransformation)
        self.tadashi4_label.setPixmap(tadashi_rotated_pixmap4)


    # GIF eklemek için fonksiyon
    # def add_gif(self):
    #     self.gif_label.setGeometry(0, 0, self.background_label.geometry().width(), self.background_label.geometry().height())
    #     self.gif_label.setStyleSheet("background-color: rgba(0, 0, 0, 0);")  # Arka planı transparan yapıyoruz
        
    #     movie = QMovie("images/jarvis.gif") 
    #     movie.setScaledSize(self.gif_label.size())
    #     self.gif_label.setMovie(movie)
    #     movie.start()


def run_ui():
    app = QApplication(sys.argv)
    window = UI()
    window.show()
    sys.exit(app.exec_())
    
if __name__ == "__main__":
    run_ui()