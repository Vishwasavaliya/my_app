frappe.listview_settings['Customer'] = {
    onload: function(listview) {
        // 1) Add an item under the "Actions" / menu
        listview.page.add_menu_item(__('My Custom Action'), function() {
            my_custom_action(listview);
        });
    }
};
function my_custom_action(listview) {
    const checked = listview.get_checked_items();  
    if (!checked || checked.length === 0) {
        frappe.msgprint(__('Please select at least one Customer.'));
        return;
    }
    const names = checked.map(d => d.name);
    frappe.confirm(
        __('Run custom action on {0} customer(s)?', [names.length]),
        function() {
            frappe.call({
                method: 'my_app.api.customer_actions.process_custom_action',
                args: { customers: JSON.stringify(names) },
                freeze: true,
                freeze_message: __('Processing...'),
                callback: function(r) {
                    if (!r.exc) {
                        frappe.msgprint(r.message || __('Done'));
                        listview.refresh();
                    } else {
                        frappe.msgprint(__('Error: {0}', [r.exc]));
                    }
                }
            });
        }
    );
}

