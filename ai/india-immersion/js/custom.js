window.addEventListener("scroll", function () {
  if (window.scrollY > 300) {
    document.querySelector(".header-menu").classList.add("fixed");
  } else {
    document.querySelector(".header-menu").classList.remove("fixed");
  }
});

const listSelect = document.querySelectorAll(".menu-list-ul");
const homeIcon = document.querySelector(".menu-item");

homeIcon.addEventListener("click", function () {
  listSelect.forEach((item) => {
    item.classList.toggle("show");
  });
});
