$(document).ready(function () {
    $(window).scroll(function () {
        if ($(this).scrollTop() > 100) {
            $('.header').addClass('newClass');
        } else {
            $('.header').removeClass('newClass');
        }
    });


    $('.navigation').prepend('<div class="close">x</div>');
    $('.navigation .close').click(function () {
        $(this).parent().removeClass('show');
    });
    $('.resp-toggle').click(function () {
        $('.navigation').addClass('show')
    })

    $(".summits-tabs ul li , .heading-tab").click(function () {
        //alert();
        let summitId = $(this).attr("data-id");
        $(".summits-tabs ul li , .heading-tab").removeClass("active");
        $(this).addClass("active");
        $(".summits-tabs-content").slideUp();
        $("#" + summitId).slideDown();
    });
    $(".summits-tabs-content .list-heading").click(function () {
        $(".summits-tabs-content .list-heading").removeClass("active");
        $(".summits-tabs-content .desc").slideUp();
        $(this).addClass("active");
        $(this).next().slideDown();
    });

    $('.close-btn').click(function () {
        $(".due-alert").fadeOut();
    })
});