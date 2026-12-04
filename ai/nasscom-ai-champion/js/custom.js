$(document).ready(function () {
  $(".resp-menu").click(function () {
    $(".main-box").toggleClass("show");
  });
});
const headerMenu = document.querySelector(".header-menu");
document.addEventListener("scroll", function () {
  if (document.documentElement.scrollTop > 50) {
    headerMenu.classList.add("fixed");
  } else {
    headerMenu.classList.remove("fixed");
  }
});
$(document).ready(function () {
  $(".first-slider ul").owlCarousel({
    items: 6,
    loop: true,
    autoplay: true,
    nav: false,
    dots: false,
     margin: 10,
    slideTransition: "linear",
    autoplayTimeout: 2000,
    autoplaySpeed: 2000,
    autoplayHoverPause: true,
    responsive: {
      0: {
        items: 2,
        nav: true,
      },
      700: {
        items: 3,
        nav: true,
      },
      800: {
        items: 6,
        nav: true,
      },
    },
  });

  $(".second-slider ul").owlCarousel({
    items: 6,
    loop: true,
    autoplay: true,
    nav: false,
    margin: 10,
    dots: false,
    rtl: true,
    slideTransition: "linear",
    autoplayTimeout: 2000,
    autoplaySpeed: 2000,
    autoplayHoverPause: true,
    responsive: {
      0: {
        items: 2,
        nav: true,
      },
      700: {
        items: 3,
        nav: true,
      },
      800: {
        items: 6,
        nav: true,
      },
    },
  });
});
