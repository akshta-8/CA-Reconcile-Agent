# This file will define ki humein bill se exact kya data chahiye or saath hi check kregi ki photo blur toh nhi hai or GSTIN valid format mein hai ya nhi 

import re
from typing import Optional
from pydantic import BaseModel, Field, field_validator

class InvoiceExtraction(BaseModel):
    is_readable: bool = Field(
        description="False if the image is too blurry, cropped, or unreadable to extract key fields."
    )
    blur_reason: Optional[str] = Field(
        default=None,
        description="If is_readable is False, explain briefly what is unclear (e.g., 'Total amount is cut off')."
    )
    vendor_name: Optional[str] = Field(default=None, description="Name of the supplier/shop")
    vendor_gstin: Optional[str] = Field(default=None, description="15-character Indian GSTIN of vendor")
    invoice_number: Optional[str] = Field(default=None, description="Invoice or Bill number")
    invoice_date: Optional[str] = Field(default=None, description="Date in YYYY-MM-DD format")
    taxable_amount: Optional[float] = Field(default=None, description="Amount before GST")
    cgst: Optional[float] = Field(default=0.0, description="CGST amount")
    sgst: Optional[float] = Field(default=0.0, description="SGST amount")
    igst: Optional[float] = Field(default=0.0, description="IGST amount")
    total_amount: Optional[float] = Field(default=None, description="Final payable total amount")

    @field_validator("vendor_gstin")
    @classmethod
    def validate_gstin_format(cls, v: Optional[str]) -> Optional[str]:
        if not v:
            return None
        v = v.strip().upper()
        pattern = r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z]{1}[1-9A-Z]{1}Z[0-9A-Z]{1}$"
        if not re.match(pattern, v):
            return f"INVALID_FORMAT:{v}"
        return v