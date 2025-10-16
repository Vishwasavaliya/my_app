# Copyright (c) 2025, vishwa and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document


# class LibraryMember(Document):
# 	pass
import frappe
from frappe.model.document import Document

class LibraryMember(Document):
    def before_save(self):
        self.full_name = " ".join([p for p in [self.first_name, self.last_name] if p])
