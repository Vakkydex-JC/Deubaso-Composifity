# Deubaso Composifity: config
# Developer: Vakkydex_JC
# Project: https://github.com/Vakkydex-JC/Deubaso-Composifity
# Telegram channel: https://t.me/Jitus_Circus



# Стандартные библиотеки
import json
import sys
from pathlib import Path

# Сторонние библиотеки
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtSvg import *
from PySide6.QtWidgets import *



# Корневая папка проекта
if getattr(sys, 'frozen', False):
    bundle = Path(getattr(sys, '_MEIPASS', Path(sys.executable).resolve().parent))
    project = Path(sys.executable).resolve().parent
    if not (bundle / 'assets' / 'config' / 'sites.json').is_file():
        bundle = project
else:
    bundle = Path(__file__).resolve().parent.parent.parent
    project = bundle

# Индивидуальная папка
(project / 'data').mkdir(parents = True, exist_ok = True)

# Файлы
files = {
    'assets': {
        'config': {
            'colors': bundle / 'assets' / 'config' / 'colors.json',
            'config': bundle / 'assets' / 'config' / 'config.py',
            'sites': bundle / 'assets' / 'config' / 'sites.json',
            'styles': bundle / 'assets' / 'config' / 'styles.py',
            'window': bundle / 'assets' / 'config' / 'window.py'
        },
        'fonts': {
            'font': bundle / 'assets' / 'fonts' / 'universal_antiqua.ttf',
            'font_logs': bundle / 'assets' / 'fonts' / 'jetbrains_mono_nl.ttf'
        },
        'images': {
            'png': {
                'logo': bundle / 'assets' / 'images' / 'png' / 'logo.png',
                'preview': bundle / 'assets' / 'images' / 'png' / 'preview.png'
            },
            'svg': {
                'blocks': {
                    'clock': bundle / 'assets' / 'images' / 'svg' / 'bars' / 'clock.svg',
                    'folder': bundle / 'assets' / 'images' / 'svg' / 'bars' / 'folder.svg'
                },
                'buttons': {
                    'github': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'github.svg',
                    'info': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'info.svg',
                    'logs': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'logs.svg',
                    'settings': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'settings.svg',
                    'stop': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'stop.svg',
                    'telegram': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'telegram.svg',
                    'tiktok': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'tiktok.svg',
                    'trash': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'trash.svg'
                },
                'other': {
                    'download': bundle / 'assets' / 'images' / 'svg' / 'other' / 'download.svg',
                    'link': bundle / 'assets' / 'images' / 'svg' / 'other' / 'link.svg'
                }
            },
            'icon': bundle / 'assets' / 'images' / 'icon.ico'
        }
    },
    'bin': {
        'ffmpeg': bundle / 'bin' / 'ffmpeg.exe',
        'ffprobe': bundle / 'bin' / 'ffprobe.exe'
    },
    'data': {
        'history': project / 'data' / 'history.json',
        'logs': project / 'data' / 'logs.log',
        'settings': project / 'data' / 'settings.json'
    },
    'modules': {
        'core': project / 'modules' / 'core.py',
        'history': project / 'modules' / 'history.py',
        'info': project / 'modules' / 'info.py',
        'initialization': project / 'modules' / 'initialization.py',
        'logger': project / 'modules' / 'logger.py',
        'logs': project / 'modules' / 'logs.py',
        'main': project / 'modules' / 'main.py',
        'settings': project / 'modules' / 'settings.py'
    }
}

# Сайты
with open(files['assets']['config']['sites'], encoding = 'utf-8') as file:
    sites = json.load(file)

# Цвета
with open(files['assets']['config']['colors'], encoding = 'utf-8') as file:
    colors = json.load(file)

# Настройки
if not files['data']['settings'].is_file():
    settings = {
        'path': str(Path.home() / 'Videos'),
        'history': 1
    }
    with open(files['data']['settings'], 'w', encoding = 'utf-8') as file:
        json.dump(settings, file, indent = 2, ensure_ascii = False)
else:
    with open(files['data']['settings'], encoding = 'utf-8') as file:
        settings = json.load(file)

# История
if not files['data']['history'].is_file():
    with open(files['data']['history'], 'w', encoding = 'utf-8') as file:
        json.dump({}, file, indent = 2, ensure_ascii = False)

# Константы
factor = {'KiB': 1_024, 'MiB': 1_048_576, 'GiB': 1_073_741_824}

name = 'Deubaso Composifity'
version = '2027.01.01.0'

size_window = (1000, 600)
size_preview = (534, 300)
size_icon = QSize(30, 30)
size_big = 50
size_small = 30

border_radius_small = 10
border_radius_big = 15

font_small = 14
font_big = 18
font_family = ''

margin = 20
length = size_window[0] - margin * 2
