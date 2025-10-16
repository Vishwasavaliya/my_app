frappe.ready(function() {
    // Hide About dropdown
    let aboutDropdown = document.querySelector('.navbar .about-dropdown');
    if (aboutDropdown) {
        aboutDropdown.style.display = 'none';
    }

    // Hide another example button: Login
    let loginBtn = document.querySelector('.navbar .login-btn');
    if (loginBtn) {
        loginBtn.style.display = 'none';
    }
});
