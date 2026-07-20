# Virtual Body Measurements

Browser-based body measurement for uniform sizing via webcam.

```
python3 -m venv venv && source venv/bin/activate && pip install flask
python3 app.py
```

## Tailscale (HTTPS required for camera)

```bash
sudo tailscale funnel --bg 5000
# -> https://<hostname>.ts.net/
```

## Jetson Orin (CUDA)

```bash
pip install mediapipe flask opencv-python-headless
python3 app.py
```

## Files

| File | Purpose |
|------|---------|
| `app.py` | Flask server |
| `index.html` | Measurement UI (PoseNet/TF.js) |
| `test.html` | Test page for images |
| `test-images/` | Sample photos |
| `requirements.txt` | Python deps |
