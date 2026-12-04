$(document).ready(function () {
    new WOW().init();

    $('.resp-menu').click(function () {
        $(this).next().slideToggle();
    });
    var w = $(window).width();
    if (w < 1100) {
        $(".navigation ul li").click(function () {
            $(".navigation ul").slideUp();
        })
    };

    $(window).scroll(function () {
        if ($(this).scrollTop() > 50) {
            $('.header').addClass('newClass');
        } else {
            $('.header').removeClass('newClass');
        }
    });
})