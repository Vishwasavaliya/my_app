// frappe.ready(function() {
// 	// bind events here
// 	frappe.web_form.after_load = () => {
//     frappe.msgprint('Please fill all values carefully');
// };

// frappe.web_form.after_load = () => {
//     // init script here
//     frappe.web_form.on('enable', (field, value) => {
//         frappe.msgprint('Hi User');
//     });

//     frappe.web_form.on('dob', (field, value) => {
//         if (value) {
//             dob = new Date(value);
//             var today = new Date();
//             var age = Math.floor((today - dob) / (365.25 * 24 * 60 * 60 * 1000));
//             frappe.web_form.set_value("age", [age]);
//         }
//     });
// };
// frappe.web_form.validate = () => {
//     email_id = frappe.web_form.get_value("email");
//     var pattern = /^\w+([.-]?\w+)*@\w+([.-]?\w+)*(\.\w{2,3})+$/;
//     if(!pattern.test(email_id) && email_id){
//         frappe.msgprint('Enter a valid email address');
//         return false;
//     }

//     mobileNum = frappe.web_form.get_value("mob_no");
//     var validateMobNum = /^\d*(?:\.\d{1,2})?$/;
//     if (!validateMobNum.test(mobileNum) && mobileNum) {
//         frappe.msgprint('Enter a valid Mobile number');
//         return false;
//     }
//     return true;
// }
// })
// // })


frappe.ready(function() {
    // After the web form is loaded
    frappe.web_form.after_load = () => {
        frappe.msgprint('Please fill all values carefully');

        // Event when 'enable' field changes
        frappe.web_form.on('enable', (field, value) => {
            frappe.msgprint('Hi User');
        });

        // Event when 'dob' field changes
        frappe.web_form.on('dob', (field, value) => {
            if (value) {
                let dob = new Date(value);
                let today = new Date();
                let age = Math.floor((today - dob) / (365.25 * 24 * 60 * 60 * 1000));
                frappe.web_form.set_value("age", age);
            }
        });
    };

    // Validation before submission
    frappe.web_form.validate = () => {
        let email_id = frappe.web_form.get_value("email");
        let pattern = /^\w+([.-]?\w+)*@\w+([.-]?\w+)*(\.\w{2,3})+$/;
        if(email_id && !pattern.test(email_id)) {
            frappe.msgprint('Enter a valid email address');
            return false;
        }

        let mobileNum = frappe.web_form.get_value("mob_no");
        let validateMobNum = /^\d{10}$/;  // Assuming 10 digit mobile number
        if(mobileNum && !validateMobNum.test(mobileNum)) {
            frappe.msgprint('Enter a valid 10-digit Mobile number');
            return false;
        }

        return true;
    };
});

