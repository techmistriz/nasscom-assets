$(document).ready(function () {
    $('.menu-bar').click(function () {
        $('.main-header').toggleClass('showNavigation');
    });

    window.addEventListener("scroll", function () {
        if (window.scrollY > 100) {
            document.querySelector(".main-header").classList.add("fixed");
        } else {
            document.querySelector(".main-header").classList.remove("fixed");
        }
    });

    $('.first-slider').owlCarousel({
        items: 6,
        margin: 20,
        loop: true,
        autoplay: true,
        nav: false,
        dots: false,
        slideTransition: 'linear',
        autoplayTimeout: 2000,
        autoplaySpeed: 2000,
        autoplayHoverPause: true,
        responsive: {
            0: {
                items: 3,
            },
            599: {
                items: 5,
            },
            1200: {
                items: 6,
            }
        }
    })
    $('.second-slider').owlCarousel({
        items: 6,
        margin: 20,
        loop: true,
        autoplay: true,
        nav: false,
        dots: false,
        rtl: true,
        slideTransition: 'linear',
        autoplayTimeout: 2000,
        autoplaySpeed: 2000,
        autoplayHoverPause: true,
        responsive: {
            0: {
                items: 3,
            },
            599: {
                items: 5,
            },
            1200: {
                items: 6,
            }
        }
    })



});
document.addEventListener("DOMContentLoaded", function () {
    const tabItems = document.querySelectorAll("#tabList li");
    const tabImage = document.getElementById("tabImage");

    // On page load: use active li or fallback to first
    let activeItem = document.querySelector("#tabList li.active") || tabItems[0];
    if (activeItem) {
        const firstImg = activeItem.getAttribute("data-img");
        tabImage.src = firstImg;
    }

    tabItems.forEach(item => {
        item.addEventListener("mouseenter", () => {
            const imgSrc = item.getAttribute("data-img");

            // Smooth transition
            tabImage.classList.add("fade-out");
            setTimeout(() => {
                tabImage.src = imgSrc;
                tabImage.classList.remove("fade-out");
            }, 200);

            // Active class switch
            tabItems.forEach(i => i.classList.remove("active"));
            item.classList.add("active");
        });
    });
});



document.addEventListener("DOMContentLoaded", function () {
    const tabLinks = document.querySelectorAll(".partner_tabing ul li a");
    const tabContents = document.querySelectorAll(".partner_tabing_content .tab_item");

    // Hide all tabs except the first
    tabContents.forEach((tab, index) => {
        tab.style.display = index === 0 ? "block" : "none";
    });

    tabLinks.forEach(link => {
        link.addEventListener("click", function (e) {
            e.preventDefault();

            // Remove 'active' class from all tabs
            tabLinks.forEach(l => l.classList.remove("active"));

            // Add 'active' to clicked tab
            this.classList.add("active");

            // Hide all content
            tabContents.forEach(tab => tab.style.display = "none");

            // Show clicked tab content
            const target = this.getAttribute("href");
            const content = document.querySelector(target);
            if (content) content.style.display = "block";
        });
    });
});
