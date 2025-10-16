// Copyright (c) 2025, vishwa and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Product Catalogue", {
// 	refresh(frm) {

// 	},
// });
frappe.ui.form.on('Product Catalogue', {
    stock: function(frm) {
        if (frm.doc.stock == 0) {
            frm.set_value('availability', 'Out of Stock');
        } else {
            frm.set_value('availability', 'In Stock');
        }
    }
});
