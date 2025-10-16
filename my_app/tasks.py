# import frappe
# import string
# import random
# def all():
#     pass
# def cron():
#     print("Inserting a new note")
#     letters = string.ascii_letters
#     note = " ".join(random.choice(letters) for i in range(20))
#     new_note = frappe.get_doc({"doctype": "Note",
#                                "title": note
#                                })
#     new_note.insert()
#     frappe.db.commit()


# import frappe
# from frappe.utils.background_jobs import enqueue

# def run_everytime():
#     frappe.logger().info("Running every tick - real-time task executed!")
#     print("run_everytime executed")

# def hourly_cleanup():
#     frappe.logger().info("Hourly cleanup completed!")
#     print("hourly_cleanup executed")

# def daily_backup():
#     frappe.logger().info("Daily database backup done!")
#     print("daily_backup executed")

# def monthly_billing():
#     frappe.logger().info("Monthly billing cycle executed!")
#     print("monthly_billing executed")

# def morning_reminder():
#     frappe.logger().info("Good morning team!")
#     print(" morning team!")

# def every_15_mins():
#     frappe.logger().info("Running every 15 minutes")
#     print("every 15 minutes")

# def friday_evening():
#     frappe.logger().info("Friday vibes triggered!")
#     print("Friday evening")

# def generate_big_report():
#     enqueue(_generate_big_report)  

# def _generate_big_report():
#     frappe.logger().info("Huge report generated in background!")

# def ping():
#     frappe.logger().info("short job executed!")



import frappe
from frappe.utils.background_jobs import enqueue
from frappe.utils import now
def create_task_log(title, status="Success", details=None):
    log = frappe.get_doc({
        "doctype": "Custom Task Log",
        "title": title,
        "status": status,
        "execution_time": now(),
        "details": details
    })
    log.insert(ignore_permissions=True)
    frappe.db.commit()

def run_everytime():
    create_task_log("Run Everytime executed")
    frappe.logger().info("Running every tick - real-time task executed!")
    print("run_everytime executed")

def daily_backup():
    create_task_log("Daily Backup executed")
    frappe.logger().info("Daily database backup done!")
    print("daily_backup executed")

def generate_big_report():
    enqueue(_generate_big_report)

def _generate_big_report():
    create_task_log("Big Report generated in background")
    frappe.logger().info("Huge report generated in background!")

