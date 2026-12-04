document.addEventListener("DOMContentLoaded", function () {
  const toggleBtn = document.querySelector(".headersec__toggle-btn");
  const menu = document.querySelector(".headersec__menu");

  toggleBtn.addEventListener("click", function () {
    toggleBtn.classList.toggle("active");
    menu.classList.toggle("active");
  });
});




const banners = document.querySelectorAll('.secondry-box');

banners.forEach(item => {
  item.addEventListener('mouseenter', () => {
    item.classList.add('hovered');
  });

  item.addEventListener('mouseleave', () => {
    item.classList.remove('hovered');
  });
});
