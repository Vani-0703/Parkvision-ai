import io, json, cv2, numpy as np
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from ultralytics import YOLO

app = FastAPI(title="PARKVISION AI API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])
model = YOLO("yolov8n.pt")
VEHICLES = {2, 3, 5, 7}  # car, motorcycle, bus, truck

@app.get("/health")
def health(): return {"status": "ok"}

@app.post("/detect")
async def detect(file: UploadFile = File(...), slots: str = Form("[]")):
    """slots: JSON list of {"id": "A-01", "polygon": [[x,y],...]} in image pixels."""
    img = cv2.imdecode(np.frombuffer(await file.read(), np.uint8), cv2.IMREAD_COLOR)
    if img is None: return JSONResponse({"error": "Unsupported image"}, 400)
    boxes = [b for b in model(img)[0].boxes if int(b.cls) in VEHICLES]
    result = []
    for s in json.loads(slots):
        poly = np.array(s["polygon"], np.int32)
        occ, conf = False, 0.0
        for b in boxes:
            x1, y1, x2, y2 = map(float, b.xyxy[0])
            if cv2.pointPolygonTest(poly, ((x1 + x2) / 2, (y1 + y2) / 2), False) >= 0:
                occ, conf = True, max(conf, float(b.conf))
        cv2.polylines(img, [poly], True, (0, 0, 255) if occ else (0, 220, 120), 2)
        result.append({"id": s["id"], "status": "occupied" if occ else "vacant", "confidence": round(conf, 2)})
    for b in boxes:
        x1, y1, x2, y2 = map(int, b.xyxy[0]); cv2.rectangle(img, (x1, y1), (x2, y2), (255, 160, 0), 2)
    cv2.imwrite("annotated.jpg", img)
    return {"vehicles": len(boxes), "slots": result, "annotated": "/annotated.jpg"}
