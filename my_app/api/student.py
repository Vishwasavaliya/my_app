# import frappe
# import json

# @frappe.whitelist(allow_guest=True)
# def create_student(payload=None):
#     if not payload:
#         return {"status": "error", "message": "No payload provided"}
#     try:
#         data = json.loads(payload)
#         allowed_grades = ["Grade A", "Grade B", "Grade C", "Grade D", "Grade E"]
#         allowed_status = ["Passed", "Failed", "Excellent"]
#         grade = data.get("grade")
#         status = data.get("status")
#         if grade not in allowed_grades:
#             return {"status": "error", "message": f"Invalid grade: {grade}"}
#         if status not in allowed_status:
#             return {"status": "error", "message": f"Invalid status: {status}"}
#         student = frappe.get_doc({
#             "doctype": "Student",
#             "student_id": data.get("student_id"),
#             "name1": data.get("name1"),
#             "gender": data.get("gender"),
#             "grade": grade,
#             "status": status,
#             "student_details": []  
#         })
#         for detail in data.get("student_details", []):
#             student.append("student_details", {
#                 "subject_name": detail.get("subject_name"),
#                 "marks_obtained": detail.get("marks_obtained")
#             })
#         student.insert(ignore_permissions=True)
#         frappe.db.commit()
#         return {
#             "status": "success",
#             "message": "Student created successfully",
#             "student": student.name
#         }
#     except Exception as e:
#         return {"status": "error", "message": str(e)}



import frappe
import json
@frappe.whitelist(allow_guest=True)
def create_student():
    try:
        if frappe.request.data:
            data = json.loads(frappe.request.data)
        else:
            data = frappe.local.form_dict or {}
        student = frappe.new_doc("Student")
        student.student_id = data.get("student_id")
        student.name1 = data.get("name1")
        student.date_of_birth = data.get("date_of_birth")
        student.gender = data.get("gender")
        student.grade = data.get("grade")
        student.enrollment_date = data.get("enrollment_date")
        student.total_marks = data.get("total_marks")
        student.max_total_marks = data.get("max_total_marks")
        student.status = data.get("status")
        student.activity_status = data.get("activity_status")
        student.notes = data.get("notes")
        student.percentage = data.get("percentage")
        subjects = data.get("subjects", [])
        if isinstance(subjects, list):
            for subject in subjects:
                student.append("subjects", {
                    "subject_name": subject.get("subject_name"),
                    "marks_obtained": subject.get("marks_obtained"),
                    "max_marks": subject.get("max_marks")
                })
        student.insert(ignore_permissions=True)
        frappe.db.commit()
        return {
            "success": True,
            "message": f"Student '{student.name1}' created successfully!",
            "student_id": student.name
        }
    except Exception as e:
        frappe.log_error(message=frappe.get_traceback(), title="Student Creation Error")
        frappe.local.response.http_status_code = 500
        return {
            "success": False,
            "error": str(e)
        }
