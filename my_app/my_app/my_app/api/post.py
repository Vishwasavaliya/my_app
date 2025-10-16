import frappe

@frappe.whitelist(methods=['POST'])
def post_example():
    return {'message': 'POST API working'}
