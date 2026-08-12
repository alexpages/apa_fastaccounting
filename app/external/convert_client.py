import base64
import httpx

from config import settings

async def call_convert_to_jpg(filename, pdf_bytes) -> list[bytes]:
    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            settings.convert_api_url,
            headers={"Authorization": f"Bearer {settings.api_token}"},
            files={"file": (filename, pdf_bytes, "application/pdf")}
        )
        if response.status_code != 200:
            raise Exception(f"Failed to convert PDF to JPG: {response.text}")
        data = response.json()["data"]["image"]
    return [base64.b64decode(image.split(",", 1)[1]) for image in data]

