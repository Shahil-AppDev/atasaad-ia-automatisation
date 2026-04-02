from openai import AsyncOpenAI
from app.core.config import settings

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)


async def generate_script(niche: str, tone: str, duration_seconds: int) -> str:
    word_count = int(duration_seconds * 2.5)

    system_prompt = (
        "You are an expert TikTok content strategist specializing in viral short-form video scripts. "
        "Write in the creator's voice — punchy, direct, and optimized for watch time retention."
    )

    user_prompt = (
        f"Write a TikTok script for the '{niche}' niche.\n"
        f"Tone: {tone}\n"
        f"Target length: ~{word_count} words ({duration_seconds}s video)\n"
        f"Include: strong hook (first 3 seconds), value delivery, and a clear CTA.\n"
        f"Format: plain text, no stage directions."
    )

    response = await client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.8,
        max_tokens=800,
    )

    return response.choices[0].message.content or ""
