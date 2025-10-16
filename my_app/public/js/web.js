console.log("web.js from my_app is loaded!");

document.addEventListener("DOMContentLoaded", function() {
  const notice = document.createElement("div");
  notice.className = "myapp-notice";
  notice.innerText = "This is injected into the Portal by my_app!";
  (document.querySelector("header") || document.body).prepend(notice);
});
