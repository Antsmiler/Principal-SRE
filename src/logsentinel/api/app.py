from fastapi import FastAPI, WebSocket
from src.logsentinel.config import load_config, LogSentinelConfig
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import os

app = FastAPI()
templates = Jinja2Templates(directory=os.path.join(os.path.dirname(__file__), '../../web/templates'))
app.mount("/static", StaticFiles(directory=os.path.join(os.path.dirname(__file__), '../../web/static')), name="static")

config: LogSentinelConfig | None = None

@app.on_event("startup")
def startup_event():
    global config
    config_path = os.getenv("LOGSENTINEL_CONFIG", "config.sample.yml")
    config = load_config(config_path)

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return templates.TemplateResponse("index.html", {"request": None})

# API endpoint for dashboard data
@app.get("/api/watchers")
def get_watchers():
    if config:
        return {"watchers": [w.name for w in config.watchers]}
    return {"watchers": []}

@app.websocket("/ws/{watcher}")
async def websocket_endpoint(websocket: WebSocket, watcher: str):
    await websocket.accept()
    # TODO: Stream log lines for watcher
    await websocket.send_text(f"Live tail for {watcher} coming soon...")
    await websocket.close()
