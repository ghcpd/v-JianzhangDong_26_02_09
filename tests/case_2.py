from app.analyzer import analyze

def run():
    items = [{"value": 10}, {"value": 30}]
    result = analyze(items)
    assert result == 20


if __name__ == "__main__":
    run()
