import frappe
def before_install():
    frappe.logger().info("before_install hook executed")
def after_install():
    frappe.logger().info("after_install hook executed")
    if not frappe.db.exists("Customer Group", "Default Group"):
        frappe.get_doc({
            "doctype": "Customer Group",
            "customer_group_name": "Default Group"
        }).insert(ignore_permissions=True)
def before_save_customer(doc, method):
    doc.customer_name = doc.customer_name.upper()
def after_delete_customer(doc, method):
    frappe.logger().info(f"Customer {doc.name} deleted")
