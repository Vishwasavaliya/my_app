# Copyright (c) 2025, vishwa and contributors
# For license information, please see license.txt

# import frappe
# from frappe.model.document import Document
# class ServersideScripting(Document):
	# pass


# from frappe.model.document import Document
# import frappe
# class ServersideScripting(Document):
#     def validate(self):
#         frappe.msgprint("Hello from 'validate' event")

# class ServersideScripting(Document):
#     def before_save(self):
#         frappe.throw("Hello from 'before_save' event") 
# 

# class ServersideScripting(Document):
#     def after_insert(self):
#         frappe.throw("Hello from 'after_insert' event") 

# class ServersideScripting(Document):
#     def on_update(self):
#         frappe.msgprint("Hello from 'on_update' event")

# class ServersideScripting(Document):
#     def before_submit(self):
#         frappe.msgprint("Hello from 'before_submit' event")

# class ServersideScripting(Document):
#     def on_submit(self):
#         frappe.msgprint("Hello from 'on_submit' event")

# class ServersideScripting(Document):
#     def on_cancel(self):
#         frappe.msgprint("Hello from 'on_cancel' event")

# class ServersideScripting(Document):
#     def on_trash(self):
#         frappe.msgprint("Hello from 'trash' event")        
        
# class ServersideScripting(Document):
#     def after_delete(self):
#         frappe.msgprint("Hello from 'after_delete' event")  
# from frappe.model.document import Document
# import frappe

# class ServersideScripting(Document):
#     def validate(self):
#         full_name = f"{self.first_name} {self.middle_name} {self.last_name}"
#         frappe.msgprint("Hello My full name is '{0}'".format(full_name))
        
# class ServersideScripting(Document):
#     def validate(self):
#         # Example: fetch values from child table fieldname = "family_members"
#         for row in self.get("family_members"):
#             frappe.msgprint(
#                 f"Family Member: {row.name1}, Relation: {row.relation}, Age: {row.age}"
#             )
# from frappe.model.document import Document
# import frappe
# from frappe import _

# class ServersideScripting(Document):

#     def validate(self):
#         self.get_document()

#     def get_document(self):
#         # Fetch another document by doctype and name
#         doc = frappe.get_doc('Client-Side Scripting', self.client_side_doc)

#         # Show single field values
#         frappe.msgprint(_("The First Name is {0} and Age is {1}").format(doc.first_name, doc.age))

#         # Loop through child table
#         for row in doc.get("family_members"):
#             frappe.msgprint(_(
#                 "{0}. The family member name is '{1}' and relation is '{2}'"
#             ).format(row.idx, row.name1, row.relation))

# from frappe.model.document import Document
# import frappe

# class ServersideScripting(Document):
#     def validate(self):
#         # Delete a specific document
#         frappe.delete_doc('Client Side Scripting', 'PR-0012')
#         frappe.msgprint("Document PR-0013 deleted successfully")


    # def validate(self):
    #     self.new_document()

    # def new_document(self):
    #     # Create a new document of another doctype
    #     doc = frappe.new_doc('Client-Side Scripting') 
    #     doc.first_name = 'Jake'
    #     doc.last_name = 'Jay'
    #     doc.age = 14

    #     # Save the new document to DB
    #     doc.insert()
    #     frappe.msgprint(f"New document created with name: {doc.name}")

#    def validate(self):
#     self.new_document()
#    def new_document(self):
#     doc = frappe.new_doc('Client-Side Scripting')
#     doc.first_name = 'Bally'
#     doc.age = 13
#     doc.insert()        

#    def validate(self):
#     self.save_document()
#    def save_document(self):
#     doc = frappe.new_doc('Client-Side Scripting')
#     doc.first_name = 'Danny'
#     doc.age = 33
#     doc.save()       

# from frappe.model.document import Document
# import frappe

# class ServersideScripting(Document):

#     def validate(self):
#         self.delete_document()

    # def delete_document(self):
    #     # Load an existing document by doctype and name
    #     doc = frappe.get_doc('Client-Side Scripting', 'PR-0015')
        
    #     # Delete the document
    #     doc.delete()
    #     frappe.msgprint("Document PR-0015 deleted successfully")

# from frappe.model.document import Document
# import frappe

# class ServersideScripting(Document):

#     def validate(self):
#         self.db_set_document()
#     def db_set_document(self):
#         doc = frappe.get_doc('Client-Side Scripting', 'PR-0016')
#         doc.db_set('age', 45)

# from frappe.model.document import Document
# import frappe
# from frappe import _

# class ServersideScripting(Document):
#     def validate(self):
#         self.get_list()

#     def get_list(self):
#         # Fetch records from another doctype
#         docs = frappe.db.get_list(
#             'Client-Side Scripting',   
#             filters={'enable': 1},     
#             fields=['first_name', 'age']
#         )

#         # Loop through results and print
#         for d in docs:
#             frappe.msgprint(_("The Parent First Name is {0} and Age is {1}")
#                             .format(d.first_name, d.age))

# from frappe.model.document import Document
# import frappe

# class ServersideScripting(Document):
#     @frappe.whitelist()
#     def frm_call(self, msg):
#         # return f"Server method received: {msg}"
#         import time
#         time.sleep(4)
#         return f"Server method received: {msg}"

# import frappe
# from frappe.model.document import Document

# class ServersideScripting(Document):
#     # you can still add DocType class methods here
#     pass

# # Standalone whitelisted function
# @frappe.whitelist()
# def frappe_call(msg):
#     return f"Server method received: {msg}"


from frappe.model.document import Document
import frappe

class ServersideScripting(Document):

    def validate(self):
        frappe.msgprint("Event: validate")

    def before_save(self):
        frappe.msgprint("Event: before_save")

    def after_insert(self):
        frappe.msgprint("Event: after_insert")

    def on_update(self):
        frappe.msgprint("Event: on_update")

    def before_submit(self):
        frappe.msgprint("Event: before_submit")

    def on_submit(self):
        frappe.msgprint("Event: on_submit")

    def on_cancel(self):
        frappe.msgprint("Event: on_cancel")

    def on_trash(self):
        frappe.msgprint("Event: on_trash")

    def after_delete(self):
        frappe.msgprint("Event: after_delete")
