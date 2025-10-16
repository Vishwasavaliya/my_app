// Copyright (c) 2025, vishwa and contributors
// For license information, please see license.txt

// frappe.query_reports["Student Script Report"] = {
// 	"filters": [

// 	]
// };

frappe.query_reports["Student Script Report"] = {
  "filters": [
    {
      "fieldname": "student_id",
      "label": __("Student ID"),
      "fieldtype": "Data"
    },
    {
      "fieldname": "grade",
      "label": __("Grade"),
      "fieldtype": "Select",
      "options": ["", "Grade A", "Grade B", "Grade C", "Grade D", "Grade E"]
    }
  ]
};
