// Copyright (c) 2025, vishwa and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Student Details", {
//     marks: function(frm, cdt, cdn) {
//         let row = locals[cdt][cdn];
//         if (row.marks != null && row.marks < 0) {
//             frappe.msgprint(__('Marks cannot be negative'));
//             frappe.model.set_value(cdt, cdn, 'marks', null);
//             frm.refresh_field('subjects');
//         }
//     }
// });

frappe.ui.form.on("Student Details", {
    marks_obtained: function(frm, cdt, cdn) {
        let row = locals[cdt][cdn];

        if (row.marks_obtained < 0) {
            frappe.msgprint("Marks cannot be negative");
            // frappe.model.set_value(cdt, cdn, "marks_obtained", null);
        }

        if (row.max_marks && row.marks_obtained > row.max_marks) {
            frappe.msgprint("Marks cannot be greater than Max Marks");
            frappe.model.set_value(cdt, cdn, "marks_obtained", null);
        }
    }
});


