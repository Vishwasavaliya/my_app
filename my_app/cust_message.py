import frappe
from frappe import _
def customer_on_update(doc, method=None):
    primary = getattr(doc, "primary_address", None)
    if primary:
        frappe.msgprint(_("Customer details updated (primary address selected)"))

