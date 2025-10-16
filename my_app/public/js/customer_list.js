frappe.listview_settings['Customer'] = {
    add_fields: ['customer_name'],
    button: {
        show: function (doc) {
            return true; 
        },
        get_label: function () {
            return __('Quick Action');
        },
        get_description: function (doc) {
            return __('Open Customer {0}', [doc.name]);
        },
        action: function (doc) {
            frappe.set_route('Form', 'Customer', doc.name);
        }
    }
};
