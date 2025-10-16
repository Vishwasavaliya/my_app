# import frappe
# def send_sales_invoice_email(doc, method):
#     recipient = doc.get("contact_email")
#     if not recipient and doc.customer:
#         recipient = frappe.db.get_value("Customer", doc.customer, "email_id")
#     if not recipient:
#         frappe.log_error(f"No email found for Sales Invoice {doc.name}", "Sales Invoice Email Missing")
#         return
#     try:
#         pdf = frappe.get_print(
#             doc.doctype,
#             doc.name,
#             print_format="Standard",
#             as_pdf=True
#         )
#         message = f"""
#         Hello {doc.get('customer') or ''},

#         Please find attached your Sales Invoice {doc.name}.

#         Thank you,
#         {frappe.defaults.get_global_default("company") or "Our Company"}
#         """
#         frappe.enqueue(
#             method=frappe.sendmail,
#             queue="short",
#             recipients=[recipient],
#             subject=f"Sales Invoice {doc.name}",
#             message=message,
#             attachments=[{
#                 "fname": f"{doc.name}.pdf",
#                 "fcontent": pdf
#             }],
#             reference_doctype=doc.doctype,
#             reference_name=doc.name,
#             now=False
#         )
#     except Exception:
#         frappe.log_error(frappe.get_traceback(), "send_sales_invoice_email_error")



import frappe
def get_notification_config():
    return {
        "for_doctype": {
            "Student": {
                "on_update": "my_app.notifications.notify_student_update",
                "after_insert": "my_app.notifications.notify_student_creation",
            }
        }
    }

def notify_student_creation(doc, method=None):
    frappe.sendmail(
        recipients=["vishwasavaliya402@gmail.com"],
        subject=f"New Student Created: {doc.name1}",
        message=f"A new student <b>{doc.name1}</b> has been created with ID {doc.student_id}."
    )

def notify_student_update(doc, method=None):
    frappe.sendmail(
        recipients=["vishwasavaliya402@gmail.com"],
        subject=f"Student Updated: {doc.name1}",
        message=f"The student record <b>{doc.name1}</b> was updated."
    )
