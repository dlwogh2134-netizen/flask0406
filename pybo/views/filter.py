import locale

def format_datetime(value, fmt='%Y년 %m월 %d일 %p %I:%M'):
    return value.strftime(fmt)

locale.setlocale(locale.LC_TIME, '')