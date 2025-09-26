import requests, mimetypes
from pathlib import Path
import constant

MODEL_ID = constant.MODELID
API_KEY  = constant.APIKEY
CONF_TH  = constant.CONF_TH

def check_car_server(image_path: str) -> int:
    # Get images
    p = Path(image_path)
    assert p.exists(), f"Missing image: {p}"
    # Given by chatgpt... this help us figure out the file type
    mime = mimetypes.guess_type(p.name)[0] or "application/octet-stream"

    # Call the server
    url = f"https://detect.roboflow.com/{MODEL_ID}"
    params = {"api_key": API_KEY, "confidence": CONF_TH}

    # Request for response
    with open(p, "rb") as f:
        r = requests.post(url, params=params,
                          files={"file": (p.name, f, mime)}, timeout=60)
    # got a json data type
    r.raise_for_status()
    data = r.json()

    # loop through th json data type to see if there is any "car" class
    preds = data.get("predictions", []) or []
    found = any((str(d.get("class","")).lower() == "car") and
                (float(d.get("confidence",0)) >= CONF_TH) for d in preds)
    
    # return if found
    return 1 if found else 0

