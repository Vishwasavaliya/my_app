import frappe
@frappe.whitelist(allow_guest=True)
def get_customers(page=1, limit=10, search=""):
    if frappe.local.request.method == "GET":
        page = int(page)
        limit = int(limit)
        filters = {}
        if search:
            filters["customer_name"] = ["like", f"%{search}%"]
        customers = frappe.get_all(
            "Customer",
            filters=filters,
            fields=["name", "customer_name", "customer_group", "custom_unique_row"],
            limit_start=(page - 1) * limit,
            limit_page_length=limit
        )
        return {
            "status": "ok",
            "total": len(customers),
            "data": customers
        }
    else:
        return {"error": "Use GET method only"}
@frappe.whitelist(allow_guest=True)
def create_customer():
    if frappe.local.request.method == "POST":
        data = frappe.local.form_dict
        customer_name = data.get("customer_name")
        if not customer_name:
            return {"error": "Customer name is required!"}
        customer = frappe.get_doc({
            "doctype": "Customer",
            "customer_name": customer_name,
            "customer_id": data.get("customer_id"),
            "custom_unique_row": data.get("custom_unique_row")
        })
        customer.insert()
        frappe.db.commit()
        return {"status": "created", "customer": customer.as_dict()}
    else:
        return {"error": "POST method expected"}
@frappe.whitelist(allow_guest=True)
def update_customer():
    if frappe.local.request.method == "PUT":
        data = frappe.local.form_dict
        name = data.get("name")
        if not name:
            return {"error": "Customer 'name' is required!"}
        customer = frappe.get_doc("Customer", name)
        customer.flags.ignore_permissions = True
        if data.get("customer_name"):
            customer.customer_name = data.get("customer_name")
        if data.get("customer_group"):
            customer.customer_group = data.get("customer_group")
        customer.save()
        frappe.db.commit()
        return {"status": "updated", "customer": customer.as_dict()}
    else:
        return {"error": "Use PUT method only"}
@frappe.whitelist(allow_guest=True)
def patch_customer(name, customer_name=None, customer_group=None):
    if frappe.local.request.method == "PATCH":
        try:
            customer = frappe.get_doc("Customer", name)
            customer.flags.ignore_permissions = True
            if customer_name:
                customer.customer_name = customer_name
            if customer_group:
                customer.customer_group = customer_group
            customer.save()
            frappe.db.commit()
            return {
                "status": "patched",
                "message": f"Customer '{name}' updated successfully!",
                "customer": customer.as_dict()
            }
        except frappe.DoesNotExistError:
            frappe.log_error(f"Customer '{name}' not found", "Patch Customer Error")
            return {"error": f"Customer '{name}' not found"}
        except Exception as e:
            frappe.log_error(f"Patch error: {str(e)}", "Patch Customer Error")
            return {"error": str(e)}
    else:
        return {"error": "Only PATCH"}
