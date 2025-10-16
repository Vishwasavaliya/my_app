import frappe
def get_context(context):
    route = frappe.form_dict.get("route")
    name = frappe.db.get_value("Product", {"route": route}, "name")
    if not name:
        context.title = "Product not found"
        context.message = f"No product exists with route: {route}"
        return context
    doc = frappe.get_doc("Product", name)
    context.doc = doc
    context.no_cache = 1
    return context


