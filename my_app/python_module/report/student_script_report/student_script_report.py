# Copyright (c) 2025, vishwa and contributors
# For license information, please see license.txt

import frappe
# def execute(filters=None):
# 	columns, data = [], []
# 	return columns, data

def execute(filters=None):
    columns = [
        {"label": "Student ID", "fieldname": "student_id", "fieldtype": "Data", "width": 120},
        {"label": "Name", "fieldname": "name1", "fieldtype": "Data", "width": 180},
        {"label": "Gender", "fieldname": "gender", "fieldtype": "Data", "width": 80},
        {"label": "Grade", "fieldname": "grade", "fieldtype": "Data", "width": 100},
        {"label": "Percentage", "fieldname": "percentage", "fieldtype": "Float", "width": 100},
        {"label": "Status", "fieldname": "status", "fieldtype": "Data", "width": 100}
    ]
    data = frappe.get_all(
        "Student",
        fields=["student_id", "name1", "gender", "grade", "percentage", "status"],
        filters=filters,
        order_by="student_id"
    )
    return columns, data
