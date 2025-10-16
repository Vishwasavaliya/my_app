import frappe
def create_sales_order_workflow():
    if frappe.db.exists("Workflow", "Sales Order Approval Workflow"):
        frappe.msgprint("Workflow already exists.")
        return
    workflow = frappe.get_doc({
        "doctype": "Workflow",
        "workflow_name": "Sales Order Approval Workflow",
        "document_type": "Sales Order",
        "is_active": 1,
        "send_email_alert": 1,
        "workflow_state_field": "workflow_state",
        "states": [
            {
                "state": "Draft",
                "doc_status": 0,
                "allow_edit": "Sales User",
                "update_field": "status",
                "update_value": "Draft",
            },
            {
                "state": "Approved",
                "doc_status": 0,
                "allow_edit": "Sales Manager",
                "update_field": "status",
                "update_value": "Approved",
            },
            {
                "state": "Delivered",
                "doc_status": 1,
                "allow_edit": "System Manager",
                "update_field": "status",
                "update_value": "Delivered",
            },
        ],
        "transitions": [
            {
                "state": "Draft",
                "action": "Submit for Approval",
                "next_state": "Approved",
                "allowed": "Sales User",
                "allow_self_approval": 0,
            },
            {
                "state": "Approved",
                "action": "Mark as Delivered",
                "next_state": "Delivered",
                "allowed": "Sales Manager",
                "allow_self_approval": 1,
            },
        ],
    })
    workflow.insert(ignore_permissions=True)
    frappe.db.commit()
    frappe.msgprint("Sales Order Workflow created successfully.")
