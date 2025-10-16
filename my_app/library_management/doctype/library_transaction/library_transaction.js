// Copyright (c) 2025, vishwa and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Library Transaction", {
// 	refresh(frm) {

// 	},
// });

frappe.ui.form.on('Library Transaction', {
  date(frm) { set_due(frm); },
  type(frm) { set_due(frm); },
  refresh(frm) { set_due(frm); }
});
async function set_due(frm){
  if (frm.doc.type === 'Issue' && frm.doc.date){
    const settings = await frappe.db.get_single_value('Library Settings', 'loan_period');
    const d = frappe.datetime.add_days(frm.doc.date, settings || 0);
    frm.set_value('due_date', d);
  } else {
    frm.set_value('due_date', null);
  }
}
