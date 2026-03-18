from fastapi import FastAPI
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class Review(BaseModel):
    text: str

@app.post("/reply")
def reply(review: Review):
    prompt = f"""
你是一个专业酒店客服。

请回复用户评价：
- 语气礼貌
- 简短（30-60字）
- 好评就感谢
- 差评要道歉并改进

评价：
{review.text}
"""

    res = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return {"reply": res.choices[0].message.content}
