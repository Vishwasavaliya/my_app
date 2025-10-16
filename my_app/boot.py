import frappe
def my_bootinfo(bootinfo):
    bootinfo["my_custom_message"] = "Welcome to My App"
    todo_count = frappe.db.count("ToDo", {"owner": frappe.session.user, "status": "Open"})
    bootinfo["open_todos"] = todo_count
    bootinfo["my_app_settings"] = {
        "enable_feature_x": True,
        "theme_color": "#9333ea"
    }
    return bootinfo

