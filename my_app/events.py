from my_app.python_module.doctype.student.student import Student
from frappe.model.document import Document
import frappe

class CustomStudent(Document):
    def before_save(self):
        # frappe.msgprint("CustomStudent.before_save triggered")

        rows = self.get("subjects") or []
        obtained = sum((r.get("marks_obtained") or 0) for r in rows)
        maximum = sum((r.get("max_marks") or 0) for r in rows)

        self.total_marks = obtained
        self.max_total_marks = maximum
        self.percentage = round((obtained / maximum * 100), 2) if maximum else 0

        if self.percentage < 33:
            self.status = "Failed"
        elif self.percentage <= 50:
            self.status = "Passed"
        else:
            self.status = "Excellent"




