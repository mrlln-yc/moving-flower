# A Flower for You — Python + Render

A small Flask website with a flower animation, floating hearts, and two interactive buttons. Python serves the page; the flower motion is animated in the browser with CSS.

## Run locally

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

Install and run:

```bash
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in a browser.

## Deploy on Render

1. Upload `app.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. In Render, choose **New + → Web Service** and connect that repository.
3. Use these settings:
   - **Runtime:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
4. Deploy. Share the `onrender.com` URL when the service is Live.

No environment variables are required.
