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

    $('.tab').click(function () {
        var tabId = $(this).data('tab');
        $('.tab').removeClass('active');
        $('.tab-content').removeClass('active');
        $(this).addClass('active');
        $('#' + tabId).addClass('active');
    });

    $('.banner_slider').owlCarousel({
        loop: true,
        margin: 0,
        nav: true,
        dots: false,
        center: true,
        autoplay: true,
        autoplayTimeout: 3000,
        autoplayHoverPause: true,
        smartSpeed: 800,
        responsive: {
            0: {
                items: 1
            }
        }
    });

    $('.accordion-header').click(function () {
        const $header = $(this);
        const $content = $header.next('.accordion-content');
        const $item = $header.closest('.accordion-item');
        $('.accordion-content').not($content).slideUp(300);
        $('.accordion-item').not($item).removeClass('active');
        $content.stop(true, true).slideToggle(300);
        $item.toggleClass('active');
    });


});


document.addEventListener("DOMContentLoaded", function () {
    const links = document.querySelectorAll(".youtube_btn");

    links.forEach(link => {
        link.addEventListener("click", function (e) {
            e.preventDefault();

            const videoId = this.getAttribute("data-video-id");
            if (!videoId) return;

            const videoUrl = `${videoId}`;

            const popup = document.createElement("div");
            popup.className = "youtube-popup-overlay";
            popup.innerHTML = `<div class="youtube-popup-content">
                                    <span class="close-btn">&times;</span>
                                    <iframe width="560" height="315" src="${videoUrl}" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
                                    </div>
                                `;

            document.body.appendChild(popup);
            document.body.style.overflow = "hidden";

            const closePopup = () => {
                popup.remove();
                document.body.style.overflow = "";
            };

            popup.querySelector(".close-btn").addEventListener("click", closePopup);
            popup.addEventListener("click", event => {
                if (event.target === popup) closePopup();
            });

            // close on ESC
            document.addEventListener("keydown", function escHandler(ev) {
                if (ev.key === "Escape") {
                    closePopup();
                    document.removeEventListener("keydown", escHandler);
                }
            });
        });
    });
});
