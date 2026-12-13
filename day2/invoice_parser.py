import json
from pathlib import Path


def summarize_invoice(filepath: str) -> dict:
    raw_text = Path(filepath).read_text(encoding="utf-8")
    invoice: dict = json.loads(raw_text)

    delivered_items = [item for item in invoice["line_items"] if item["delivered"]]
    pending_items = [item for item in invoice["line_items"] if not item["delivered"]]

    subtotal = sum(item["unit_price"] * item["qty"] for item in delivered_items)
    tax = subtotal * invoice["tax_rate"]
    grand_total = subtotal + tax

    return {
        "invoice_id": invoice["invoice_id"],
        "supplier": invoice["supplier"],
        "delivered_count": len(delivered_items),
        "pending_count": len(pending_items),
        "subtotal": round(subtotal, 2),
        "tax": round(tax, 2),
        "grand_total": round(grand_total, 2),
    }


if __name__ == "__main__":
    invoice_summary = summarize_invoice("day2/invoice.json")
    print(json.dumps(invoice_summary, indent=4))
