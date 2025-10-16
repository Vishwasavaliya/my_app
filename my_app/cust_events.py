# import frappe
# import re

# def set_customer_group_count(doc, method):
    
#     if doc.customer_group:
#         count = frappe.db.count('Customer', {
#             'customer_group': doc.customer_group
#         })
#         doc.custom_customer_group_count = count
#     else:
#         doc.custom_customer_group_count = 0

import frappe
def update_customer_group_count(doc, method):
    if not doc.customer_group:
        return
    if method == "on_trash":
        count = frappe.db.count("Customer", {"customer_group": doc.customer_group}) - 1
    else:
        count = frappe.db.count("Customer", {"customer_group": doc.customer_group})
    if count < 0:
        count = 0
    frappe.db.sql("""
        UPDATE `tabCustomer`
        SET custom_customer_group_count = %s
        WHERE customer_group = %s
    """, (count, doc.customer_group))
    doc.custom_customer_group_count = count
