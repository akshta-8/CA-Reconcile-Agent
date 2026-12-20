# Ab gemini-2.5-flash use karke image ko seedha upar wale Pydantic schema mein extract karenge

import os
from dotenv import load_dotenv
from google import genai
from PIL import Image
from app.schemas.invoice import InvoiceExtraction

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def extract_invoice_from_image(image_path: str) -> InvoiceExtraction:
    img = Image.open(image_path)

    prompt = """
    You are an expert Indian Chartered Accountant assistant.
    Extract the GST invoice details from this image accurately.
    - If the image is blurry or key details (Total, Date, Vendor) are unreadable, set is_readable to False.
    - Convert invoice_date strictly to YYYY-MM-DD format.
    - Do not guess numbers if they are not visible; leave them null.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=[prompt, img],
        config={
            "response_mime_type": "application/json",
            "response_schema": InvoiceExtraction,
            "temperature": 0.0,
        },
    )

    return InvoiceExtraction.model_validate_json(response.text)