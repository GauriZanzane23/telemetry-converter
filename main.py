from datetime import datetime

def iso_to_millis(iso_str):
    dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
    return int(dt.timestamp() * 1000)

def convertFromFormat1(jsonObject):
    return {
        "deviceID": jsonObject.get("deviceID"),
        "temperature": jsonObject.get("temperature"),
        "humidity": jsonObject.get("humidity"),
        "timestamp": iso_to_millis(jsonObject.get("timestamp"))
    }

def convertFromFormat2(jsonObject):
    return {
        "deviceID": jsonObject.get("id"),
        "temperature": jsonObject.get("metrics", {}).get("temp"),
        "humidity": jsonObject.get("metrics", {}).get("hum"),
        "timestamp": iso_to_millis(jsonObject.get("time"))
    }

# Simple test
if __name__ == "__main__":
    import json
    with open("data-1.json") as f:
        d1 = json.load(f)
    with open("data-2.json") as f:
        d2 = json.load(f)

    print(convertFromFormat1(d1))
    print(convertFromFormat2(d2))
