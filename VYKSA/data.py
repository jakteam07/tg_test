from datetime import *
import pytz

def check_time():
    """Проверка времени"""
    moscow_tz = pytz.timezone('Europe/Samara')
    moscow_time = datetime.now(moscow_tz).strftime('%H:%M:%S')
    return moscow_time
    