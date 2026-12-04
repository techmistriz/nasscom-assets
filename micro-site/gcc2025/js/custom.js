$(document).ready(function () {
    $(".menu .resp").click(function () {
        $(this).parent().find('.navigation').addClass("show");
    });
    $(".menu .close").click(function () {
        $(this).parent('.navigation').removeClass("show");
    });

    $(".menu-list li a").click(function () {
        $(this).closest('.navigation').removeClass("show");
    });

    $(window).scroll(function () {
        if ($(window).scrollTop() > 100) {
            $(".header-menu").addClass("fixed");
        } else {
            $(".header-menu").removeClass("fixed");
        }
    });

    $(".accordion-content:not(:first-of-type)").css("display", "none");
    $(".accordion-title").click(function () {
        $(".open").not(this).removeClass("open").next().slideUp(300);
        $(this).toggleClass("open").next().slideToggle(300);
    });


    $('.due-alert .close').click(function() {
        $(".due-alert").fadeOut();
    })
});