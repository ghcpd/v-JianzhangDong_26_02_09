from app.fetcher import fetch_json
from app.analyzer import analyze
from app.output import show_result


def main():
    data = fetch_json("https://httpbin.org/json")
    items = [{"name": "a", "value": 10}, {"name": "b", "value": 20}]
    result = analyze(items)
    show_result(result)


if __name__ == "__main__":
    main()
