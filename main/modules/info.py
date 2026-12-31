# Deubaso Composifity: info
# Developer: Vakkydex_JC
# Project: https://github.com/Vakkydex-JC/Deubaso-Composifity
# Telegram channel: https://t.me/Jitus_Circus



# Локальные модули
from config import *
from logger import Log
from styles import STYLES
from window import *

log = Log()



class INFO():
    '''Окно информации'''
    def __init__(self, parent_window):
        self.window = QMainWindow(parent_window)

        # Отрисовка
        Window(self.window, f'{name} - Info', 'Info')

        self.Info()
        self.Buttons(STYLES.social_buttons['github'])
        self.Buttons(STYLES.social_buttons['telegram'])
        self.Buttons(STYLES.social_buttons['tiktok'])

    def Info(self):
        '''Карточка'''
        text = (
            '© JITUS CIRCUS, 2026–2027. The source code is licensed under the MIT License. Deubaso Composifity and the Jitus Circus logo are the property of Vakkydex_JC. All other trademarks, product names, and logos mentioned are the property of their respective owners.'
            '\n\nAdult video downloader. It downloads videos and previews in the best quality.'
            '\n\nYou have the right to use and make unlimited copies of this application. The author does not provide or imply any guarantees. The author is not responsible for data loss, damages, loss of profits, or any other type of loss resulting from the use or inability to use this application.'
            '\n\nAny suggestions, requests, or comments are welcome!'
        )

        card = QFrame(self.window)
        card.setGeometry(margin, 95, length, 416)
        card.setStyleSheet(f'''
            QFrame {{
                background-color: {colors['other']['fill']};
                border: 2px solid {colors['other']['stroke']};
                border-radius: {border_radius_small}px;
            }}
        ''')

        pixmap = QPixmap(str(files['assets']['images']['png']['logo'])).scaled(
            245, 245,
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation
        )
        icon = QLabel(card)
        icon.setGeometry(margin, margin, 250, 250)
        icon.setPixmap(pixmap)
        icon.setStyleSheet(f'''
            QFrame {{
                background: transparent;
            }}
        ''')

        title = QLabel(name, card)
        title.setGeometry(margin * 2 + 250, 15, 654, size_big)
        title.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter)
        title.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        title.setStyleSheet(f'''
            QLabel {{
                {STYLES.empty}
                
                color: {colors['signal']['text']};
                font-size: 30px;
            }}
        ''')

        info = QLabel(text, card)
        info.setGeometry(margin * 2 + 250, 75, 654, 397)
        info.setWordWrap(True)
        info.setAlignment(Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)
        info.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        info.setStyleSheet(f'''
            QLabel {{
                {STYLES.empty}

                color: {colors['signal']['text']};
                font-size: {font_big}px;
            }}
        ''')

    def Buttons(self, button: dict) -> QPushButton:
        '''Кнопка'''
        button_body = QPushButton('', self.window)
        button_body.setGeometry(*button['geometry'])
        button_body.setToolTip(button['tooltip'])
        button_body.setIcon(QIcon(str(button['icon']).replace('\\', '/')))
        button_body.setIconSize(size_icon)
        button_body.setCursor(Qt.CursorShape.PointingHandCursor)
        button_body.setStyleSheet(f'''
            {STYLES.button}
            {STYLES.button_hover}
            {STYLES.button_pressed}
            {STYLES.tooltip}
        ''')

        def Link():
            '''Переход по ссылке'''
            QDesktopServices.openUrl(QUrl(button['link']))

        button_body.clicked.connect(Link)

    def Show(self):
        '''Показ окна'''
        self.window.show()
        self.window.raise_()
        self.window.activateWindow()
