const toggle = document.getElementById("menu-toggle");
const sidebar = document.getElementById("sidebar");

toggle.addEventListener("click", () => {
  toggle.classList.toggle("active");
  sidebar.classList.toggle("active");
});
