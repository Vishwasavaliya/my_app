import frappe

@frappe.whitelist(methods=['PUT'])
def put_example():
    return {'message': 'PUT API working'}
