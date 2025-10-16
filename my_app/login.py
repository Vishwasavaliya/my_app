import frappe
def library_transaction_validate(doc, method):
    if doc.type == "Issue" and not doc.library_member:
        frappe.throw("Library Member is required for Issue.")
def library_transaction_on_submit(doc, method):
    if doc.type == "Issue":
        frappe.db.set_value("Article", doc.article, {
            "status": "Issued",
            "issued_to": doc.library_member,
            "due_date": doc.due_date
        })


def after_login(login_manager):
    user = login_manager.user
    frappe.logger().info(f"User logged in: {user}")
    frappe.local.session['welcome_msg'] = f"Hello {user}, welcome back!"
    frappe.get_doc({
        "doctype": "Login Activity",
        "user": user,
        "activity": "Login"
    }).insert(ignore_permissions=True)
def after_logout(login_manager):
    user = login_manager.user
    frappe.logger().info(f"User logged out: {user}")
    frappe.get_doc({
        "doctype": "Login Activity",
        "user": user,
        "activity": "Logout"
    }).insert(ignore_permissions=True)

