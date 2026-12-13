import asyncio
import os

import httpx
from dotenv import load_dotenv
from pydantic import BaseModel

load_dotenv()


class ExternalUser(BaseModel):
    id: int
    name: str
    email: str
    website: str


async def fetch_user(user_id: int) -> ExternalUser:
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(url)
        response.raise_for_status()
        return ExternalUser.model_validate(response.json())


async def main() -> None:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key or api_key == "PAST_YOUR_KEY_HERE":
        print("Warning : Gemini api key is missing...")
    else:
        print("Loaded Gemini api key..")

    user = await fetch_user(1)
    print("Validated API user: ")
    print(user.model_dump_json(indent=2))


if __name__ == "__main__":
    asyncio.run(main())
