import asyncio
from app.external.convert_client import call_convert_to_jpg
from app.external.ocr_client import call_receipt_ocr

async def main():
    # Test the convert API with a sample PDF file
    print(f"======== TEST CONVERT API ========")

    with open("testdata.pdf", "rb") as f:
        pdf_bytes = f.read()
    images = await call_convert_to_jpg("testdata.pdf", pdf_bytes)
    print(f"Got {len(images)} images")
    print(f"First image size: {len(images[0])} bytes")

    # Test the OCR API with a sample PDF file
    print(f"======== TEST OCR API ========")
    result = await call_receipt_ocr(images[0])
    print(result)

asyncio.run(main())
