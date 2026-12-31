import random
from datetime import datetime

HOLIDAY_COLORS = {
    "12-24-2026": [409643, 11607601, 16777214],
    "12-25-2026": [409643, 11607601, 16777214],
    "12-31-2026": [13938487, 12632256, 657930, 1644912],
    "01-01-2027": [13938487, 12632256, 657930, 1644912],
}

def is_holiday():
    current_date = datetime.now().strftime("%m-%d-%Y")
    return current_date in HOLIDAY_COLORS

def get_holiday_color():
    current_date = datetime.now().strftime("%m-%d-%Y")
    if current_date in HOLIDAY_COLORS:
        return random.choice(HOLIDAY_COLORS[current_date])