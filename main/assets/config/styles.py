# Deubaso Composifity: styles
# Developer: Vakkydex_JC
# Project: https://github.com/Vakkydex-JC/Deubaso-Composifity
# Telegram channel: https://t.me/Jitus_Circus



# Локальные модули
from config import *



class STYLES:
    '''QSS-стили'''
    empty = '''
        background: transparent;
        border: none;
    '''

    tooltip = f'''
        QToolTip {{
            background-color: {colors['tooltip']['fill']};
            border: 2px solid {colors['tooltip']['stroke']};
            border-radius: 4px;

            color: {colors['signal']['text']};
            font-size: {font_big}px;
            padding: 2px;
        }}
    '''

    main_gradient = f'''
        qlineargradient(
            spread:pad,
            x1:0, y1:0, x2:0, y2:1,
            stop:0 {colors['main']['start']},
            stop:1 {colors['main']['end']}
        );
    '''

    active_gradient = f'''
        qlineargradient(
            spread:pad,
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {colors['download']['start']},
            stop:1 {colors['download']['end']}
        );
    '''

    push_gradient = f'''
        qlineargradient(
            spread:pad,
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {colors['download']['start_pressed']},
            stop:1 {colors['download']['end_pressed']}
        );
    '''

    button = f'''
        QPushButton {{
            background-color: {colors['other']['fill']};
            border: 2px solid {colors['other']['stroke']};
            border-radius: {border_radius_small}px;
        }}
    '''

    button_hover = f'''
        QPushButton:hover {{
            background-color: {colors['tooltip']['fill']};
            border-color: {colors['tooltip']['stroke']};
        }}
    '''

    button_pressed = f'''
        QPushButton:pressed {{
            background-color: {colors['other']['press']};
            border-color: {colors['other']['stroke']};
        }}
    '''

    info_blocks = {
        'speed': {
            'geometry': [574, 280, 122, 80],
            'title': 'Speed'
        },
        'max_speed': {
            'geometry': [716, 280, 122, 80],
            'title': 'Max speed'
        },
        'size': {
            'geometry': [858, 280, 122, 80],
            'title': 'Size'
        },
        'quality': {
            'geometry': [574, 380, 122, 80],
            'title': 'Quality'
        },
        'fps': {
            'geometry': [716, 380, 122, 80],
            'title': 'FPS'
        },
        'duration': {
            'geometry': [858, 380, 122, 80],
            'title': 'Duration'
        }
    }

    main_buttons = {
        'download_video': {
            'geometry': [574, size_window[1] - 70, 264, size_big],
            'title': 'Download video',
            'tooltip': 'Download video',
            'icon': None
        },
        'stop': {
            'geometry': [858, size_window[1] - 70, size_big, size_big],
            'title': None,
            'tooltip': 'Abort the download',
            'icon': files['assets']['images']['svg']['buttons']['stop']
        },
        'settings': {
            'geometry': [930, size_window[1] - 70, size_big, size_big],
            'title': None,
            'tooltip': 'Settings',
            'icon': files['assets']['images']['svg']['buttons']['settings']
        }
    }

    settings_blocks = {
        'history': {
            'geometry': [margin, 95, length, size_big],
            'tooltip': 'Record link history',
            'icon': files['assets']['images']['svg']['blocks']['clock']
        },
        'folder': {
            'geometry': [margin, 165, length, size_big],
            'tooltip': 'Path for saving downloaded videos',
            'icon': files['assets']['images']['svg']['blocks']['folder']
        }
    }

    settings_buttons = {
        'info': {
            'geometry': [margin, size_window[1] - 70, size_big, size_big],
            'tooltip': 'Info',
            'icon': files['assets']['images']['svg']['buttons']['info']
        },
        'logs': {
            'geometry': [margin * 2 + size_big, size_window[1] - 70, size_big, size_big],
            'tooltip': 'Logs',
            'icon': files['assets']['images']['svg']['buttons']['logs']
        },
        'clear_history': {
            'geometry': [margin * 3 + size_big * 2, size_window[1] - 70, size_big, size_big],
            'tooltip': 'Clear history',
            'icon': files['assets']['images']['svg']['buttons']['trash'],
            'command': 'clear'
        }
    }

    social_buttons = {
        'github': {
            'geometry': [margin, size_window[1] - 70, size_big, size_big],
            'tooltip': 'GitHub repository',
            'icon': files['assets']['images']['svg']['buttons']['github'],
            'link': 'https://github.com/Vakkydex-JC/Deubaso-Composifity'
        },
        'telegram': {
            'geometry': [margin * 2 + size_big, size_window[1] - 70, size_big, size_big],
            'tooltip': 'Telegram channel',
            'icon': files['assets']['images']['svg']['buttons']['telegram'],
            'link': 'https://t.me/Jitus_Circus'
        },
        'tiktok': {
            'geometry': [margin * 3 + size_big * 2, size_window[1] - 70, size_big, size_big],
            'tooltip': 'TikTok account',
            'icon': files['assets']['images']['svg']['buttons']['tiktok'],
            'link': 'https://www.tiktok.com/@vakkydex_jc'
        }
    }
