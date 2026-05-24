from datetime import datetime

WIDTH = 56


def _line(char: str = "─") -> str:
    return char * WIDTH


def _center(text: str) -> str:
    visible = _strip_ansi(text)
    pad = max(0, WIDTH - len(visible))
    return " " * (pad // 2) + text + " " * (pad - pad // 2)


def _strip_ansi(s: str) -> str:
    import re
    return re.sub(r"\x1b\[[0-9;]*m", "", s)


def bold(s: str) -> str:
    return f"\033[1m{s}\033[0m"


def dim(s: str) -> str:
    return f"\033[2m{s}\033[0m"


def color(s: str, code: int) -> str:
    return f"\033[{code}m{s}\033[0m"


def format_briefing(date_info: dict, weather: dict | None, quote: tuple[str, str], todos: list[str]) -> str:
    lines = []

    lines.append(color(_line("═"), 36))
    lines.append(_center(bold(color("📋  데일리 브리핑", 36))))
    lines.append(color(_line("═"), 36))
    lines.append("")

    # Date section
    lines.append(bold(f"  📅  {date_info['formatted']}"))
    extras = []
    if date_info["holiday"]:
        extras.append(color(f"🎌 {date_info['holiday']}", 33))
    if date_info["is_weekend"]:
        extras.append(color("주말", 35))
    extras.append(f"{date_info['season']}")
    extras.append(dim(f"올해 {date_info['week_of_year']}주차 / {date_info['day_of_year']}번째 날"))
    for e in extras:
        lines.append(f"      {e}")

    lines.append("")
    lines.append(dim(f"  {_line()}"))

    # Weather section
    if weather:
        lines.append(bold(f"  🌤️  날씨 — {weather['city']}"))
        lines.append(f"      {weather['icon']}  {weather['description']}  {weather['temp']}°C  (체감 {weather['feels_like']}°C)")
        lines.append(f"      최저 {weather['temp_min']}°C / 최고 {weather['temp_max']}°C  |  습도 {weather['humidity']}%")
        lines.append(f"      바람  {weather['wind_dir']}  {weather['wind_speed']} km/h")
    else:
        lines.append(dim("  🌤️  날씨 정보 없음  (OPENWEATHER_API_KEY 설정 필요)"))

    lines.append("")
    lines.append(dim(f"  {_line()}"))

    # Quote section
    q_text, q_author = quote
    lines.append(bold("  💬  오늘의 명언"))
    quoted = '"' + q_text + '"'
    lines.append(f"      {color(quoted, 32)}")
    lines.append(f"      {dim(f'— {q_author}')}")

    lines.append("")
    lines.append(dim(f"  {_line()}"))

    # TODO section
    lines.append(bold("  ✅  오늘의 할 일"))
    if todos:
        for i, todo in enumerate(todos, 1):
            lines.append(f"      {dim(str(i) + '.')}  {todo}")
    else:
        lines.append(dim("      (할 일이 없습니다. todo.txt 파일에 추가해보세요)"))

    lines.append("")
    lines.append(color(_line("═"), 36))
    lines.append(dim(_center(f"생성 시각  {datetime.now().strftime('%H:%M')}")))
    lines.append(color(_line("═"), 36))

    return "\n".join(lines)
