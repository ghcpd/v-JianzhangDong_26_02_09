from app.fetcher import fetch_json

def run():
    data = fetch_json("https://httpbin.org/json")
    assert "slideshow" in data


if __name__ == "__main__":
    run()
