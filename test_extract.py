from app.services.extractor import extract_invoice_from_image

result = extract_invoice_from_image("samples/bill1.png")
print(result.model_dump_json(indent=2))

# Basic Math Check (Rule-based validation)
if result.is_readable and result.taxable_amount and result.total_amount:
    calc_total = round(result.taxable_amount + (result.cgst or 0) + (result.sgst or 0) + (result.igst or 0), 2)
    if abs(calc_total - result.total_amount) > 1.0:
        print(f"⚠️ Math Mismatch! Calculated: {calc_total}, Extracted Total: {result.total_amount}")
    else:
        print("✅ Math verified!")