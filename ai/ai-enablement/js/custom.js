$(document).ready(function () {
  $(".resp-menu").click(function () {
    $(".main-box").toggleClass("show");
  });
  $(".accordion-content:not(:first-of-type)").css("display", "none");
  $(".accordion-title").click(function () {
    $(".open").not(this).removeClass("open").next().slideUp(300);
    $(this).toggleClass("open").next().slideToggle(300);
  });
  $('.tab').click(function() {
        var tabId = $(this).data('tab');

        $('.tab').removeClass('active');
        $(this).addClass('active');

        $('.tab-content').removeClass('active');
        $('#' + tabId).addClass('active');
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
