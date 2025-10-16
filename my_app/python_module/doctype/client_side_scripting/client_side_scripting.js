// Copyright (c) 2025, vishwa and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Client Side Scripting", {
//     refresh: function(frm) {
//         frappe.msgprint("Hello from 'refresh' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     onload: function(frm) {
//         frappe.msgprint("Hello from 'onload' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     validate: function(frm) {
//         frappe.throw("Hello from 'validate' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     before_save: function(frm) {
//         frappe.throw("Hello from 'before_save' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     after_save: function(frm) {
//         frappe.throw("Hello from 'after_save' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     enable: function(frm) {
//         frappe.msgprint("Hello from 'enable' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     age: function(frm) {
//         frappe.msgprint("Hello from 'age' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     family_members_on_form_rendered: function(frm) {
//         frappe.msgprint("Hello from 'child' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     before_submit: function(frm) {
//         frappe.throw("Hello from 'before_submit' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     on_submit: function(frm) {
//         frappe.msgprint("Hello from 'on_submit' event");
//     }
// });/
// frappe.ui.form.on("Client Side Scripting", {
//     before_cancel: function(frm) {
//         frappe.throw("Hello from 'before_cancel' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     after_cancel: function(frm) {
//         frappe.msgprint("Hello from 'after_cancel' event");
//     }
// });
// frappe.ui.form.on('Family Members', {
//     name1: function(frm) {
//         frappe.msgprint("Hello from 'name' event");
//     }
// });
// frappe.ui.form.on('Family Members', {
//     age(frm, cdt, cdn) {
//         frappe.msgprint("Hello from 'age' event");
//     }
// });
// frappe.ui.form.on('Family Member', {
//     age: function(frm, cdt, cdn) {
//         let row = locals[cdt][cdn];
//         frappe.msgprint("Hello from 'age' event. Age entered: " + row.age);
//     }
// });
// frappe.ui.form.on('Client Side Scripting', {
//     after_save: function(frm) {
//         console.log("First Name:", frm.doc.first_name);
//         console.log("Middle Name:", frm.doc.middle_name);
//         console.log("Last Name:", frm.doc.last_name);

//         // Show full name
//         frappe.msgprint(__("The full name is '{0}'", [
//             (frm.doc.first_name || "") + " " + 
//             (frm.doc.middle_name || "") + " " + 
//             (frm.doc.last_name || "")
//         ]));

//         // Show family members
//         if (frm.doc.family_members) {
//             frm.doc.family_members.forEach(row => {
//                 frappe.msgprint(__("{0}. The family member name is {1} and relation is {2}", [
//                     row.idx,
//                     row.name1,
//                     row.relation
//                 ]));
//             });
//         }
//     }

// });
// frappe.ui.form.on("Client Side Scripting", {
//     refresh: function(frm) {
// 		if(frm.is_new()){
// 			frm.set_intro('Now you can create a new client side scripting doctype')
// 		}
//         // frappe.msgprint("Hello from 'refresh' event");
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     validate: function(frm) {
// 		// frm.set_value('full_name',frm.doc.first_name +" "+ frm.doc.middle_name+ " "+ frm.doc.last_name)
//         // frappe.throw("Hello from 'validate' event");
// 		let row = frm.add_child('family_members',{
// 			name1:'John jose',
// 			relation: 'Father',
// 			age:55,
// 		})
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     enable: function(frm) {
// 		frm.set_df_property('first_name','reqd',1)
// 		frm.set_df_property('middle_name','read_only',1)
// 		frm.toggle_reqd('age',true)
//     }
// });
// frappe.ui.form.on("Client Side Scripting", {
//     refresh: function(frm) {
// 		// frm.add_custom_button('Click Me', () => {
// 		// 	frappe.msgprint(__('You Clicked Me!'));
// 		// })
// 		frm.add_custom_button('Click Me-1', () => {
// 			frappe.msgprint(__('You Clicked 1'));
// 		},'click me')
// 		frm.add_custom_button('Click Me-2', () => {
// 			frappe.msgprint(__('You Clicked 2'));
// 		},'click me')
//     }
// });

// frappe.ui.form.on('Server-side Scripting', {
//     enable: function(frm) {
//         frappe.call({
//             method: "my_app.python_module.doctype.server_side_scripting.server_side_scripting.frappe_call",
//             args: {
//                 msg: "Hello"
//             },
//             freeze: true,
//             freeze_message: __('Calling frappe_call Method'),
//             callback: function(r) {
//                 if (r.message) {
//                     frappe.msgprint(r.message);
//                 }
//             }
//         });
//     }
// });

frappe.ui.form.on("Client Side Scripting", {
    onload: function(frm) {
        console.log("Event: onload");
    },
    refresh: function(frm) {
        console.log("Event: refresh");
    },
    validate: function(frm) {
        console.log("Event: validate");
    },
    before_save: function(frm) {
        console.log("Event: before_save");
    },
    after_save: function(frm) {
        console.log("Event: after_save");
    },
    before_submit: function(frm) {
        console.log("Event: before_submit");
    },
    on_submit: function(frm) {
        console.log("Event: on_submit");
    },
    before_cancel: function(frm) {
        console.log("Event: before_cancel");
    },
    after_cancel: function(frm) {
        console.log("Event: after_cancel");
    },
    enable: function(frm) {
        console.log("Event: enable");
    },
    
    age: function(frm) {
        console.log("Event: age field changed", frm.doc.age);
    },
   
    family_members_on_form_rendered: function(frm, cdt, cdn) {
        console.log("Event: child table rendered", cdt, cdn);
    }
});

frappe.ui.form.on("Client Side Scripting", "refresh", function(frm) {
    frm.fields_dict.age.$wrapper.on('change', function() {
        console.log("Age field changed (dynamic listener):", frm.doc.age);
    });
});
