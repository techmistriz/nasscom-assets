document.querySelectorAll(".menu .resp").forEach(function (respButton) {
  respButton.addEventListener("click", function () {
    var navigation = this.parentNode.querySelector(".navigation");
    if (navigation) {
      navigation.classList.add("show");
    }
  });
});
document.querySelectorAll(".menu .close").forEach(function (closeButton) {
  closeButton.addEventListener("click", function () {
    var navigation = this.closest(".navigation");
    if (navigation) {
      navigation.classList.remove("show");
    }
  });
});
window.addEventListener("scroll", function () {
  if (window.scrollY > 100) {
    document.querySelector(".header-menu").classList.add("fixed");
  } else {
    document.querySelector(".header-menu").classList.remove("fixed");
  }
});
