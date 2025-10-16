import frappe

@frappe.whitelist(methods=['GET'])
def get_example():
    return {'message': 'GET API working'}
