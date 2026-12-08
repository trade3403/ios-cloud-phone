import os, secrets, hashlib, time
from html import escape
from urllib.parse import urlsplit
from fastapi import FastAPI, Request, HTTPException, Depends
from fastapi.responses import HTMLResponse, Response
from fastapi.security import HTTPBasic, HTTPBasicCredentials

app = FastAPI()
token = os.environ["PHONE_TOKEN"]
if len(token) < 32:
    raise RuntimeError("PHONE_TOKEN must contain at least 32 characters")
basic = HTTPBasic()
frame = None
updated = 0.0

def viewer(c: HTTPBasicCredentials = Depends(basic)):
    if not secrets.compare_digest(c.username.encode(), b"viewer") or not secrets.compare_digest(c.password.encode(), token.encode()):
        raise HTTPException(401, headers={"WWW-Authenticate": "Basic"})

@app.get("/api/health")
def health():
    return {"service": "ios-cloud-phone", "version": "0.2", "online": time.monotonic()-updated < 15 and frame is not None}

@app.post("/api/frame")
async def receive(request: Request):
    global frame, updated
    if not secrets.compare_digest(request.headers.get("authorization", "").encode(), ("Bearer "+token).encode()):
        raise HTTPException(401)
    data = bytearray()
    async for chunk in request.stream():
        data.extend(chunk)
        if len(data) > 8*1024*1024:
            raise HTTPException(413)
    if not data.startswith(b"\x89PNG\r\n\x1a\n") or hashlib.sha256(data).hexdigest() != request.headers.get("x-sha256"):
        raise HTTPException(400)
    frame, updated = bytes(data), time.monotonic()
    return {"sha256": hashlib.sha256(frame).hexdigest()}

@app.get("/api/frame", dependencies=[Depends(viewer)])
def image():
    if frame is None or time.monotonic()-updated >= 15:
        raise HTTPException(404)
    return Response(frame, media_type="image/png", headers={"Cache-Control": "no-store"})

def remote_view_url():
    """Administrator-configured HTTPS portal, not a remote access agent."""
    url = os.environ.get("REMOTE_VIEW_URL", "")
    if not url or any(ord(c) <= 32 or ord(c) == 127 for c in url) or "\\" in url:
        return None
    try:
        parts = urlsplit(url)
        if (parts.scheme != "https" or not parts.hostname or
                parts.username is not None or parts.password is not None or
                parts.query or parts.fragment):
            return None
        _ = parts.port
    except ValueError:
        return None
    return url

@app.get("/", response_class=HTMLResponse, dependencies=[Depends(viewer)])
def home():
    url = remote_view_url()
    portal = ('<p><a style="color:#8dd8ff" target="_blank" rel="noopener noreferrer" href="' + escape(url, quote=True) + '">Open authorized live desktop</a></p><p>Sign in separately to the desktop provider. Connection is not verified here.</p>' if url else '<p>Live desktop: not configured. Contact the administrator.</p>')
    return """<!doctype html><meta name="viewport" content="width=device-width"><title>iOS Simulator</title><style>body{background:#15171b;color:white;text-align:center;font:16px system-ui}img{max-width:95vw;max-height:85vh;border-radius:24px}</style><h2>iOS Simulator</h2>""" + portal + """<h3>Legacy image preview</h3><p id="status">No recent image</p><img id="screen" hidden><script>const img=document.getElementById('screen'),status=document.getElementById('status');async function refresh(){try{let r=await fetch('/api/frame',{cache:'no-store'});if(!r.ok)throw Error();let old=img.src;img.src=URL.createObjectURL(await r.blob());img.hidden=false;if(old.startsWith('blob:'))URL.revokeObjectURL(old);status.textContent='Recent image received'}catch(e){img.hidden=true;status.textContent='No recent image'}finally{setTimeout(refresh,1000)}}refresh()</script>"""
