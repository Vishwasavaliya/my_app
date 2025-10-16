# import frappe
# from my_app.python_module.doctype.student.student import Student

# class CustomStudent(Student):
#     def validate(self):
#         frappe.msgprint("Override Method")



import frappe
@frappe.whitelist()
def get_events(start, end, filters=None):
    frappe.msgprint("Welcome to my_app!")
    return [{
        "title": "Custom Event",
        "start": start,
        "end": end
    }]

# import frappe
# @frappe.whitelist()
# def get_events(start, end, filters=None):
#     frappe.log_error("Custom get_events override executed!", "Custom Hook Test")
#     return [{
#         "title": "Custom Event",
#         "start": start,
#         "end": end
#     }]
