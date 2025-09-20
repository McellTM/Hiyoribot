from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path


from app.providers.openai_client import client, MODEL_CHAT


app = FastAPI(title="Persona-only Chatbot")


# Serve the static frontend in /web
app.mount("/static", StaticFiles(directory=str(Path(__file__).parent.parent / "web")), name="static")


@app.get("/", response_class=HTMLResponse)
async def home():
  html = Path(Path(__file__).parent.parent / "web" / "index.html").read_text(encoding="utf-8")
  return HTMLResponse(html)


@app.post("/api/chat")
async def chat(req: Request):
  data = await req.json()
  user_msg = data.get("message", "")


  # Load persona rules from prompts/system.txt
  system_prompt = Path(Path(__file__).parent.parent / "prompts" / "system.txt").read_text(encoding="utf-8")


  # Compose messages for the model
  messages = [
  {"role": "system", "content": system_prompt},
  {"role": "user", "content": user_msg},
  ]


  resp = client.chat.completions.create(
  model=MODEL_CHAT,
  messages=messages,
  temperature=0.6, # a little creativity to keep the voice lively
  )


  reply = resp.choices[0].message.content
  return JSONResponse({"reply": reply})