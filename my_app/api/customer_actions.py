import frappe
from frappe import _
@frappe.whitelist()
def process_custom_action(customers):
    import json
    try:
        customers = json.loads(customers)
    except Exception:
        customers = customers.split(',')
    if not customers:
        return {"message": _("No customers provided")}
    if not frappe.has_permission("Customer", ptype="read"):
        frappe.throw(_("Not permitted"), frappe.PermissionError)
    results = []
    for name in customers:
        try:
            doc = frappe.get_doc("Customer", name)
            results.append({"customer": name, "status": "ok"})
        except Exception as e:
            frappe.log_error(frappe.get_traceback(), 'process_custom_action')
            results.append({"customer": name, "status": "error", "error": str(e)})
    return {"message": f"Processed {len(results)} customers", "results": results}
