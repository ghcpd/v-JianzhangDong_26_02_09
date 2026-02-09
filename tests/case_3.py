from app.models import Payload

def run():
    payload = Payload(items=[{"name": "x", "value": 1.5}])
    assert payload.items[0].name == "x"


if __name__ == "__main__":
    run()
