# Copyright (c) 2025, vishwa and contributors
# For license information, please see license.txt


import frappe
from frappe.model.document import Document

class Student(Document):
    def validate(self):
        total_obtained = 0
        total_max = 0

        for row in self.subjects:   
            total_obtained += row.marks_obtained or 0
            total_max += row.max_marks or 0   

        self.total_marks = total_obtained
        self.max_total_marks = total_max  

        if total_max > 0:
            self.percentage = (total_obtained / total_max) * 100
        else:
            self.percentage = 0


