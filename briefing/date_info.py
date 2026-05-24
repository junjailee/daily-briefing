from datetime import datetime
import locale

DAYS_KO = ["월요일", "화요일", "수요일", "목요일", "금요일", "토요일", "일요일"]
MONTHS_KO = ["1월", "2월", "3월", "4월", "5월", "6월",
             "7월", "8월", "9월", "10월", "11월", "12월"]

SEASONS = {
    (3, 4, 5): "봄 🌸",
    (6, 7, 8): "여름 ☀️",
    (9, 10, 11): "가을 🍂",
    (12, 1, 2): "겨울 ❄️",
}

HOLIDAYS_KR = {
    (1, 1): "신정",
    (3, 1): "삼일절",
    (5, 5): "어린이날",
    (6, 6): "현충일",
    (8, 15): "광복절",
    (10, 3): "개천절",
    (10, 9): "한글날",
    (12, 25): "크리스마스",
}


def get_date_info(now: datetime | None = None) -> dict:
    if now is None:
        now = datetime.now()

    weekday = DAYS_KO[now.weekday()]
    month = MONTHS_KO[now.month - 1]
    is_weekend = now.weekday() >= 5

    season = "알 수 없음"
    for months, name in SEASONS.items():
        if now.month in months:
            season = name
            break

    holiday = HOLIDAYS_KR.get((now.month, now.day))

    week_of_year = now.isocalendar()[1]
    day_of_year = now.timetuple().tm_yday

    return {
        "year": now.year,
        "month": now.month,
        "day": now.day,
        "weekday": weekday,
        "month_str": month,
        "is_weekend": is_weekend,
        "season": season,
        "holiday": holiday,
        "week_of_year": week_of_year,
        "day_of_year": day_of_year,
        "formatted": f"{now.year}년 {month} {now.day}일 {weekday}",
        "time_str": now.strftime("%H:%M"),
    }
