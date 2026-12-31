# Deubaso Composifity: logs
# Developer: Vakkydex_JC
# Project: https://github.com/Vakkydex-JC/Deubaso-Composifity
# Telegram channel: https://t.me/Jitus_Circus



# Стандартные библиотеки
import html
import re

# Локальные модули
from config import *
from logger import Log
from styles import STYLES
from window import *

log = Log()



class LOGS():
    '''Окно логов'''
    def __init__(self, parent_window):
        self.window = QMainWindow(parent_window)

        # Состояние
        self.filter = 'session'
        self.grid = 0
        self.rows = 0
        self.offset = 0
        self.shown = None

        # Отрисовка
        Window(self.window, f'{name} - Logs', 'Logs')

        self.Card()
        self.Button_All()
        self.Button_Session()

        # Обновление
        timer = QTimer(self.window)
        timer.setInterval(100)
        timer.timeout.connect(self.Update_Logs)
        timer.start()

    def Card(self):
        '''Карточка'''
        self.card = QFrame(self.window)
        self.card.setGeometry(20, 95, length, 416)
        self.card.setStyleSheet(f'''
            QFrame {{
                background-color: {colors['other']['fill']};
                border: 2px solid {colors['other']['stroke']};
                border-radius: {border_radius_small}px;
            }}
        ''')

        self.list = QPlainTextEdit(self.card)
        self.list.setGeometry(10, 10, length - margin, 406)
        self.list.setReadOnly(True)
        self.list.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        self.list.setStyleSheet(f'''
            QPlainTextEdit {{
                {STYLES.empty}
    
                color: {colors['signal']['info']};
                font-size: {font_small}px;
                font-family: {files['assets']['fonts']['font_logs']};
                padding: 0px 10px;
                outline: 0;
            }}
    
            QPlainTextEdit QScrollBar:vertical {{
                background: transparent;
                width: 10px;
                margin: 5px 2px;
            }}
    
            QPlainTextEdit QScrollBar::handle:vertical {{
                background: {colors['other']['press']};
                border-radius: 4px;
                min-height: 30px;
            }}
    
            QPlainTextEdit QScrollBar::add-line:vertical,
            QPlainTextEdit QScrollBar::sub-line:vertical {{
                height: 0px;
            }}
    
            QPlainTextEdit QScrollBar::add-page:vertical,
            QPlainTextEdit QScrollBar::sub-page:vertical {{
                background: transparent;
            }}
        ''')

    def Button_All(self):
        '''Кнопка всех логов'''
        self.button_all = QPushButton('All', self.window)
        self.button_all.setGeometry(margin, size_window[1] - 70, 470, size_big)
        self.button_all.setCursor(Qt.CursorShape.PointingHandCursor)
        self.button_all.clicked.connect(lambda: self.Set_Filter('all'))

    def Button_Session(self):
        '''Кнопка текущей сессии'''
        self.button_session = QPushButton('Session', self.window)
        self.button_session.setGeometry(510, size_window[1] - 70, 470, size_big)
        self.button_session.setCursor(Qt.CursorShape.PointingHandCursor)
        self.button_session.clicked.connect(lambda: self.Set_Filter('session'))
        self.Update_Buttons()

    def Update_Buttons(self):
        '''Подсветка активного фильтра'''
        active = f'''
            QPushButton {{
                background: {STYLES.active_gradient}
                border: none;
                border-radius: {border_radius_small}px;

                color: {colors['signal']['text']};
                font-size: {font_big}px;
            }}
        '''

        inactive = f'''
            QPushButton {{
                background-color: {colors['other']['fill']};
                border: 2px solid {colors['other']['stroke']};
                border-radius: {border_radius_small}px;

                color: {colors['signal']['info']};
                font-size: {font_big}px;
            }}

            QPushButton:hover {{
                background-color: {colors['tooltip']['fill']};
                border-color: {colors['tooltip']['stroke']};
            }}

            QPushButton:pressed {{
                background-color: {colors['other']['press']};
                border-color: {colors['other']['stroke']};
            }}
        '''

        self.button_all.setStyleSheet(active if self.filter == 'all' else inactive)
        self.button_session.setStyleSheet(active if self.filter == 'session' else inactive)

    def Set_Filter(self, filter: str):
        '''Установка фильтра'''
        self.filter = filter
        self.Update_Buttons()
        self.Rebuild()

    def Read_Logs(self) -> list:
        '''Чтение файла логов'''
        try:
            with open(files['data']['logs'], encoding = 'utf-8', errors = 'replace') as file:
                return file.readlines()
        except (FileNotFoundError, OSError):
            return []

    def Session_Start(self, lines: list) -> int:
        '''Начало текущего запуска'''
        for index in range(len(lines) - 1, -1, -1):
            if ' [INFO] -> Start' in lines[index]:
                return index
        return 0

    def Add_Line(self, line: str):
        '''Добавление строки лога'''
        match = re.match(r'^\[(.*?)\] \[(\w+)\] -> (.*)', line)
        if not match:
            return

        time, level, message = match.groups()
        color = colors['signal'].get(level.lower(), colors['signal']['info'])
        raw_text = f'[{time}] [{level}] -> {message}'
        text = html.escape(raw_text)

        self.list.appendHtml(f'<span style="color: {color};">{text}</span>')

    def Rebuild(self):
        '''Пересборка списка'''
        lines = self.Read_Logs()
        self.offset = self.Session_Start(lines)
        self.grid = len(lines)

        self.list.clear()
        start = self.offset if self.filter == 'session' else 0
        for line in lines[start:]:
            self.Add_Line(line)

        self.rows = len(lines)
        self.shown = self.filter
        scrollbar = self.list.verticalScrollBar()
        scrollbar.setValue(scrollbar.maximum())

    def Update_Logs(self):
        '''Обновление логов'''
        if not self.window.isVisible():
            return

        lines = self.Read_Logs()
        offset = self.Session_Start(lines)
        if offset != self.offset or len(lines) < self.rows or self.shown != self.filter:
            self.Rebuild()

        elif len(lines) > self.rows:
            scrollbar = self.list.verticalScrollBar()
            bottom = scrollbar.value() >= scrollbar.maximum() - 4
            for line in lines[self.rows:]:
                self.Add_Line(line)

            self.rows = len(lines)
            self.grid = self.rows

            if bottom:
                scrollbar.setValue(scrollbar.maximum())

    def Show(self):
        '''Показ окна'''
        self.window.show()
        self.window.raise_()
        self.window.activateWindow()
        self.Update_Logs()
