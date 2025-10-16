import re
import frappe
from frappe import _
def validate_custom_unique_row(doc, method):
    code = (doc.get("custom_unique_row") or "").strip()
    if not code:
        frappe.throw(_("Custom Unique Row is required."))
    if not re.match(r'^[A-Za-z0-9]+$', code):
        frappe.throw(_("Custom Unique Row must be alphanumeric (letters and digits only)."))
    existing = frappe.db.sql("""
        SELECT name FROM `tabCustomer`
        WHERE LOWER(custom_unique_row)=%s AND name!=%s
        LIMIT 1
    """, (code.lower(), doc.name))
    if existing:
        frappe.throw(_("Custom Unique Row '{0}' is already used by Customer: {1}").format(code, existing[0][0]))


