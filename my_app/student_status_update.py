import frappe
from frappe.utils import now_datetime, add_days
def mark_inactive_students():
    cutoff_date = add_days(now_datetime(), -30)
    students = frappe.get_all(
        "Student",
        fields=["name", "modified", "activity_status"]
    )
    for s in students:
        last_modified = s.get("modified")
        if last_modified and last_modified < cutoff_date:
            frappe.db.set_value("Student", s.name, "activity_status", "Inactive")
        else:
            frappe.db.set_value("Student", s.name, "activity_status", "Active")

    frappe.db.commit()
