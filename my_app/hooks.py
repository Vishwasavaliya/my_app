app_name = "my_app"
app_title = "My App"
app_publisher = "vishwa"
app_description = "It is a demo-app"
app_email = "vishwa123@gmail.com"
app_license = "mit"

after_install = "my_app.workflow.sales_order_workflow.create_sales_order_workflow"

app_include_js = "/assets/my_app/js/customer_list.js"

before_install = "my_app.custom_hooks.before_install"
after_install = "my_app.custom_hooks.after_install"

doc_events = {
    "Customer": {
        "before_save": "my_app.custom_hooks.before_save_customer",
        "after_delete": "my_app.custom_hooks.after_delete_customer"
    }
}

app_include_js = [
    "/assets/my_app/js/hide_buttons.js"
]

on_session_creation = [
    "my_app.api.after_login"
]

on_logout = [
    "my_app.api.after_logout"
]

website_route_rules = [
    {"from_route": "/products/<route>", "to_route": "product"}
]

doctype_list_js = {
    "Student": "public/js/student_list.js"
}
doctype_list_js = {
    "Customer": "public/js/cust_list.js"
}

app_include_js = "/assets/my_app/js/pop_message.js"

app_include_js = "/assets/my_app/js/desk.js"
app_include_css = "/assets/my_app/css/desk.css"

web_include_js = "/assets/my_app/js/web.js"
web_include_css = "/assets/my_app/css/web.css"

extend_bootinfo = "my_app.boot.my_bootinfo"

override_doctype_class = {
    "Student": "my_app.events.CustomStudent",
    # "ToDo": "custom_app.overrides.CustomToDo",
    #  "Student": "my_app.overrides.CustomStudent",
}

scheduler_events = {
    "daily": [
        "my_app.student_status_update.mark_inactive_students"
    ],
    "cron": {
        # runs every day at 14:00 (server timezone)
        "0 14 * * *": [
            "my_app.cust_scheduler.fix_customer_group_sequences"
        ]
    }
}

fixtures = [
    {
        "doctype": "Vehicle Type",
        "filters": {"is_standard": 1}
    }
]

doc_events = {
    "Customer": {
        # "before_insert": "my_app.cust_events.set_customer_group_count",
         "validate": "my_app.cust_unique.validate_custom_unique_row",
         "after_insert": "my_app.cust_events.update_customer_group_count",
        "on_update": "my_app.cust_events.update_customer_group_count",
        "on_trash": "my_app.cust_events.update_customer_group_count",
        "on_update": "my_app.cust_message.customer_on_update"
    },
    #  "Sales Invoice": {
    #     "on_submit": "my_app.notifications.send_sales_invoice_email"
    # }
}
doctype_js = {
    "Customer" : "/public/js/action.js",
}

notification_config = "my_app.notifications.get_notification_config"

override_whitelisted_methods = {
    "frappe.desk.doctype.event.event.get_events": "my_app.overrides.get_events"
}
# scheduler_events = {
#     "all": [
#         "my_app.tasks.run_everytime"
#     ],
#     "daily": [
#         "my_app.tasks.daily_backup"
#     ],
#     "cron": {
#         "0 9 * * *": [
#             "my_app.tasks.generate_big_report"
#         ]
#     }
# }

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "my_app",
# 		"logo": "/assets/my_app/logo.png",
# 		"title": "My App",
# 		"route": "/my_app",
# 		"has_permission": "my_app.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/my_app/css/my_app.css"
# app_include_js = "/assets/my_app/js/my_app.js"

# include js, css files in header of web template
# web_include_css = "/assets/my_app/css/my_app.css"
# web_include_js = "/assets/my_app/js/my_app.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "my_app/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "my_app/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"
# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "my_app.utils.jinja_methods",
# 	"filters": "my_app.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "my_app.install.before_install"
# after_install = "my_app.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "my_app.uninstall.before_uninstall"
# after_uninstall = "my_app.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "my_app.utils.before_app_install"
# after_app_install = "my_app.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "my_app.utils.before_app_uninstall"
# after_app_uninstall = "my_app.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "my_app.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# my_app/hooks.py

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	# "ToDo": "custom_app.overrides.CustomToDo"
#     # "Student": "my_app.overrides.CustomStudent"
#     "Student": "my_app.events.CustomStudent"

# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"my_app.tasks.all"
# 	],
# 	"daily": [
# 		"my_app.tasks.daily"
# 	],
# 	"hourly": [
# 		"my_app.tasks.hourly"
# 	],
# 	"weekly": [
# 		"my_app.tasks.weekly"
# 	],
# 	"monthly": [
# 		"my_app.tasks.monthly"
# 	],
#     "cron": {
#         "* * * * *": [
#             "my_app.tasks.cron"
#         ]
#     }
# }

# scheduler_events = {
#     "all": [
#         "my_app.tasks.run_everytime"
#     ],
#     "hourly": [

#         "my_app.tasks.hourly_cleanup"
#     ],

  
#     "daily": [
#         "my_app.tasks.daily_backup"
#     ],

   
#     "monthly": [
#         "my_app.tasks.monthly_billing"
#     ],


#     "cron": {
#         "0 9 * * *": ["my_app.tasks.morning_reminder"],   # Every day at 9AM
#         "*/15 * * * *": ["my_app.tasks.every_15_mins"],   # Every 15 minutes
#         "30 18 * * 5": ["my_app.tasks.friday_evening"],   # Friday at 6:30PM
#     }
# }


# Testing
# -------

# before_tests = "my_app.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "my_app.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "my_app.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["my_app.utils.before_request"]
# after_request = ["my_app.utils.after_request"]

# Job Events
# ----------
# before_job = ["my_app.utils.before_job"]
# after_job = ["my_app.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"my_app.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

