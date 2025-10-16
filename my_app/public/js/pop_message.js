frappe.ui.form.on('Customer', {
    after_save: function(frm) {
        frappe.db.get_list('Address', {
            filters: { 
                customer: frm.doc.name,
                is_primary_address: 1 
            }
        }).then((addresses) => {
            if (addresses.length > 0) {
                frappe.msgprint(__('Customer details updated'));
            }
        });
    }
});
