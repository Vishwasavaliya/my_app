frappe.ui.form.on('Customer', {
    refresh(frm) {
        setTimeout(() => {
            frm.remove_custom_button('Get Customer Group Details', 'Actions');
        }, 10);
    }
});