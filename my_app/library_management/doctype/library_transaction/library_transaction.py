# Copyright (c) 2025, vishwa and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document


# class LibraryTransaction(Document):
# 	pass

import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import add_days, today

class LibraryTransaction(Document):
    def validate(self):
        settings = frappe.get_single("Library Settings")

        # must have active paid membership on this date
        active = frappe.get_all(
            "Library Membership",
            filters={
                "library_member": self.library_member,
                "paid": 1,
                "docstatus": 1,
                "from_date": ["<=", self.date or today()],
                "to_date": [">=", self.date or today()],
            },
            limit=1,
        )
        if not active:
            frappe.throw(_("Member does not have an active membership."))

        if self.type == "Issue":
            art = frappe.get_doc("Article", self.article)
            if art.status == "Issued":
                frappe.throw(_("This article is already issued."))

            # ✅ updated fieldname
            issued_now = frappe.db.count(
                "Library Transaction",
                filters={
                    "library_member": self.library_member,
                    "type": "Issue",
                    "docstatus": 1,
                },
            ) - frappe.db.count(
                "Library Transaction",
                filters={
                    "library_member": self.library_member,
                    "type": "Return",
                    "docstatus": 1,
                },
            )
            if issued_now >= (settings.maximum_no_of_issued_articles or 0):
                frappe.throw(_("Member reached maximum issued limit."))

            # set due date
            self.due_date = add_days(self.date or today(), settings.loan_period or 0)

        if self.type == "Return":
            art = frappe.get_doc("Article", self.article)
            if art.status != "Issued" or art.issued_to != self.library_member:
                frappe.throw(_("This article is not currently issued to this member."))

    def on_submit(self):
        if self.type == "Issue":
            frappe.db.set_value("Article", self.article, {
                "status": "Issued",
                "issued_to": self.library_member,
                "due_date": self.due_date
            })
        elif self.type == "Return":
            frappe.db.set_value("Article", self.article, {
                "status": "Available",
                "issued_to": None,
                "due_date": None
            })

    def on_cancel(self):
        if self.type == "Issue":
            frappe.db.set_value("Article", self.article, {
                "status": "Available",
                "issued_to": None,
                "due_date": None
            })
        elif self.type == "Return":
            frappe.db.set_value("Article", self.article, {
                "status": "Issued",
            })
