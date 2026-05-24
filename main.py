#!/usr/bin/env python3
"""데일리 브리핑 생성기"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime

from dotenv import load_dotenv

from briefing.date_info import get_date_info
from briefing.weather import get_weather
from briefing.quotes import get_daily_quote
from briefing.formatter import format_briefing

load_dotenv()

CONFIG_PATH = Path(__file__).parent / "config.json"
TODO_PATH = Path(__file__).parent / "todo.txt"

DEFAULT_CONFIG = {
    "city": "Seoul",
    "openweather_api_key": "",
}


def load_config() -> dict:
    if CONFIG_PATH.exists():
        with open(CONFIG_PATH) as f:
            return {**DEFAULT_CONFIG, **json.load(f)}
    return DEFAULT_CONFIG.copy()


def load_todos() -> list[str]:
    if not TODO_PATH.exists():
        return []
    lines = TODO_PATH.read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in lines if l.strip() and not l.strip().startswith("#")]


def main():
    parser = argparse.ArgumentParser(description="데일리 브리핑 생성기")
    parser.add_argument("--city", help="날씨를 조회할 도시 (기본값: Seoul)")
    parser.add_argument("--no-weather", action="store_true", help="날씨 정보 제외")
    parser.add_argument("--json", action="store_true", dest="json_out", help="JSON 형식으로 출력")
    args = parser.parse_args()

    config = load_config()
    city = args.city or config.get("city", "Seoul")
    api_key = config.get("openweather_api_key") or os.getenv("OPENWEATHER_API_KEY")

    now = datetime.now()
    date_info = get_date_info(now)
    weather = None if args.no_weather else get_weather(city, api_key)
    quote = get_daily_quote(now.date())
    todos = load_todos()

    if args.json_out:
        import json as _json
        output = {
            "date": date_info,
            "weather": weather,
            "quote": {"text": quote[0], "author": quote[1]},
            "todos": todos,
        }
        print(_json.dumps(output, ensure_ascii=False, indent=2))
    else:
        print(format_briefing(date_info, weather, quote, todos))


if __name__ == "__main__":
    main()
