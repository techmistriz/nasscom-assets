$(document).ready(function () {
    $('.menu-bar').click(function () {
        $('.main-header').toggleClass('showNavigation');
    });

    window.addEventListener("scroll", function () {
        if (window.scrollY > 50) {
            document.querySelector(".main-header").classList.add("fixed");
        } else {
            document.querySelector(".main-header").classList.remove("fixed");
        }
    });

    $('.tab').click(function () {
        var tabId = $(this).data('tab');
        $('.tab').removeClass('active');
        $('.tab-content').removeClass('active');
        $(this).addClass('active');
        $('#' + tabId).addClass('active');
    });

    $('#popup').fadeIn();

    $('#closePopup').click(function () {
        $('#popup').fadeOut();
    });
});
