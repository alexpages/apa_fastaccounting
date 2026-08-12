from datetime import datetime

from sqlalchemy.orm import Session

from app.db.models import Upload, OcrResult
from app.external.convert_client import call_convert_to_jpg
from app.external.ocr_client import call_receipt_ocr

import json

async def extract_receipt_info(pdf: bytes, pdf_name: str, db: Session) -> list[OcrResult]:
    # Call convert_client to convert PDF to JPEG
    response = await call_convert_to_jpg(pdf_name, pdf)

    upload = Upload(
        name=pdf_name,
        timestamp=datetime.utcnow()
    )
    db.add(upload)
    db.flush()

    # Call ocr_client to perform OCR on the JPEG
    result = {}
    for image in response:
        result[image] = await call_receipt_ocr(image)

    ocr_results = []
    # Store the OCR result in the database
    for i, image in enumerate(response, start=1):
        ocr_result = result.get(image)
        ocr_result_object = OcrResult(
            date=datetime.strptime(ocr_result.get("date"), "%Y-%m-%d") if ocr_result.get("date") else None,
            amount=ocr_result.get("amount"),
            tel=ocr_result.get("tel"),
            issuer=ocr_result.get("issuer"),
            upload_id=upload.id,
            page_number=i,
            raw_json=json.dumps(ocr_result)
        )
        ocr_results.append(ocr_result_object)
        db.add(ocr_result_object)
    db.commit()
    return ocr_results