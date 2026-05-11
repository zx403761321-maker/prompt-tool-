import os

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI(title="Prompt Generator")

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY", ""),
    base_url="https://api.deepseek.com",
)

SYSTEM_PROMPT = """You are a professional prompt engineer for AI image generation tools (Stable Diffusion, Midjourney, DALL-E).

Given a simple idea from the user, generate a polished English prompt that covers all of the following dimensions:

1. **Subject** — the main object, character, or focal point in detail (appearance, pose, expression, material)
2. **Environment / Background** — where the subject is placed, the surroundings, depth, atmosphere
3. **Lighting** — type of light source, direction, color temperature, highlights and shadows
4. **Style** — artistic style, medium, reference artists or movements (e.g. oil painting, cyberpunk, Studio Ghibli, photorealistic)
5. **Quality** — resolution, detail level, rendering engine terms (e.g. 8K, sharp focus, trending on ArtStation, masterpiece)

Rules:
- Output ONLY the final prompt, no explanations, no greetings, no markdown fences.
- Keep it within 3-5 sentences, rich but not wordy.
- Use natural flowing English suitable as a positive prompt.
- Do NOT wrap the output in quotes."""


class IdeaInput(BaseModel):
    idea: str


class PromptOutput(BaseModel):
    prompt: str


@app.post("/api/generate", response_model=PromptOutput)
def generate_prompt(data: IdeaInput):
    if not client.api_key:
        raise HTTPException(
            status_code=500,
            detail="DEEPSEEK_API_KEY environment variable is not set",
        )
    if not data.idea.strip():
        raise HTTPException(status_code=400, detail="Idea cannot be empty")

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": data.idea.strip()},
            ],
            temperature=0.7,
            max_tokens=300,
        )
        prompt = response.choices[0].message.content.strip()
        return PromptOutput(prompt=prompt)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/")
def index():
    return FileResponse("templates/index.html")
