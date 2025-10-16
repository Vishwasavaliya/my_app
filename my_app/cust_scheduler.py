import frappe
from itertools import groupby
from frappe.utils import now_datetime
def fix_customer_group_sequences(dry_run=False):
    try:
        customers = frappe.get_all(
            "Customer",
            fields=["name", "customer_group", "custom_group_sequence", "creation"],
            order_by="customer_group asc, creation asc"
        )
        if not customers:
            frappe.logger().info("fix_customer_group_sequences: no Customer records found")
            return
        changes = []  
        for grp, group_iter in groupby(customers, key=lambda r: r["customer_group"]):
            expected = 1
            for doc in group_iter:
                name = doc["name"]
                old = doc.get("custom_group_sequence")
                try:
                    old_int = int(old) if old not in (None, "", False) else None
                except Exception:
                    old_int = None
                if old_int != expected:
                    changes.append((name, old_int, expected, grp))
                    if not dry_run:
                        frappe.db.set_value("Customer", name, "custom_group_sequence", expected, update_modified=False)
                expected += 1
        if dry_run:
            frappe.logger().info(f"fix_customer_group_sequences (dry_run): {len(changes)} planned changes")
            for c in changes[:200]: 
                frappe.logger().info(f"  {c[0]}: {c[1]} -> {c[2]} (group={c[3]})")
            return
        if changes:
            frappe.db.commit()
            frappe.logger().info(f"fix_customer_group_sequences: applied {len(changes)} updates")
        else:
            frappe.logger().info("fix_customer_group_sequences: no changes required")
    except Exception as exc:
        frappe.log_error(message=str(exc), title="fix_customer_group_sequences: exception")
        raise
