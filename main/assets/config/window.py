# Deubaso Composifity: window
# Developer: Vakkydex_JC
# Project: https://github.com/Vakkydex-JC/Deubaso-Composifity
# Telegram channel: https://t.me/Jitus_Circus



# Локальные модули
from config import *
from styles import STYLES



def Window(window, title: str, name: str):
    '''Окно'''
    window.setWindowTitle(title)
    window.setWindowIcon(QIcon(str(files['assets']['images']['png']['logo'])))
    window.setFixedSize(size_window[0], size_window[1])
    window.setStyleSheet(f'''
        QMainWindow {{
            background-color: {STYLES.main_gradient}
        }}
    ''')

    text_top = QLabel(name, window)
    text_top.setGeometry(margin, 20, length, 55)
    text_top.setAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
    text_top.setStyleSheet(f'''
        QLabel {{
            color: {STYLES.active_gradient}
            font-size: 40px;
        }}
    ''')

    text_version = QLabel(version, window)
    text_version.setGeometry(5, 5, 110, 20)
    text_version.setStyleSheet(f'''
        QLabel {{
            background: transparent;
            color: {colors['signal']['info']};
            font-size: {font_small}px;
            font-family: {files['assets']['fonts']['font_logs']};
        }}
    ''')
