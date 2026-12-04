$(document).ready(function () {
    $('.menu_bar').click(function () {
        $('.main_header').toggleClass('showNavigation');
    });

    window.addEventListener("scroll", function () {
        if (window.scrollY > 100) {
            document.querySelector(".main_header").classList.add("main_header_fixed");
        } else {
            document.querySelector(".main_header").classList.remove("main_header_fixed");
        }
    });

    $('.spotlight_slider').owlCarousel({
        loop: true,
        margin: 20,
        nav: true,
        dots: false,
        center: true,
        responsive: {
            0: {
                items: 1
            },
            600: {
                items: 2
            },
            1000: {
                items: 2.5
            }
        }
    });
    $('.initiatives_slider').owlCarousel({
        loop: true,
        margin: 10,
        nav: true,
        dots: false,
        responsive: {
            0: {
                items: 1
            },
            768: {
                items: 2
            },
            1000: {
                items: 3
            }
        }
    })
    $('.blogs_slider').owlCarousel({
        loop: true,
        margin: 10,
        nav: true,
        dots: false,
        responsive: {
            0: {
                items: 1
            },
            768: {
                items: 2
            },
            1000: {
                items: 3
            }
        }
    })
    $('.resources_slider').owlCarousel({
        loop: true,
        nav: true,
        dots: false,
        responsive: {
            0: {
                items: 1
            },
            600: {
                items: 2
            },
            768: {
                items: 3
            },
            1000: {
                items: 4
            }
        }
    })
});


