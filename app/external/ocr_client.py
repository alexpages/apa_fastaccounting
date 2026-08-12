import httpx

from config import settings

async def call_receipt_ocr(jpeg: bytes) -> dict:
    async with httpx.AsyncClient(timeout=15) as client:
        response = await client.post(
            settings.ocr_api_url,
            headers={"Authorization": f"Bearer {settings.api_token}"},
            files={"file": ("receipt.jpg", jpeg, "image/jpeg")}
        )
        if response.status_code != 200:
            raise Exception(f"Failed to call Receipt OCR API: {response.text}")

        return response.json()