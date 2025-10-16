import frappe

@frappe.whitelist(methods=['PATCH'])
def patch_example():
    return {'message': 'PATCH API working'}
