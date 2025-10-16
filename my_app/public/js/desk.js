console.log("desk.js from my_app is loaded!");

document.addEventListener("DOMContentLoaded", function() {
  const banner = document.createElement("div");
  banner.className = "myapp-banner";
  banner.innerText = "Custom Desk Banner from my_app!";
  document.body.prepend(banner);
});


