# Copyright (c) 2025, vishwa and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document


# class LibraryMembership(Document):
# 	pass
import frappe
from frappe import _
from frappe.model.document import Document

class LibraryMembership(Document):
    def validate(self):
        if self.from_date and self.to_date and self.from_date > self.to_date:
            frappe.throw(_("From Date cannot be after To Date."))

        # ensure no overlapping active membership
        overlaps = frappe.get_all(
            "Library Membership",
            filters={
                "name": ["!=", self.name],
                "library_member": self.library_member,
                "docstatus": 1,
                "from_date": ["<=", self.to_date],
                "to_date": [">=", self.from_date],
            },
            limit=1,
        )
        if overlaps:
            frappe.throw(_("Member already has an active membership in this period."))

    def before_submit(self):
        if not self.paid:
            frappe.throw(_("Cannot submit without payment (Paid must be checked)."))
