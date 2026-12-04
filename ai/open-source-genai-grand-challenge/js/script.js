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

    $(function () {
        $(".faq-question").click(function (e) {
            e.preventDefault();

            var $currentFaq = $(this).closest(".faq");
            var $answer = $currentFaq.find(".faq-answer");

            $(".faq").not($currentFaq).removeClass("active").find(".faq-answer").slideUp();
            $(".faq-question").not(this).removeClass("active");
            $currentFaq.toggleClass("active");
            $(this).toggleClass("active");
            $answer.stop(true, true).slideToggle();
        });
    });

 $(function () {
        $(".acc__title").click(function (j) {
            var dropDown = $(this).closest(".acc__card").find(".acc__panel");
            $(this).closest(".acc").find(".acc__panel").not(dropDown).slideUp();

            if ($(this).hasClass("active")) {
                $(this).removeClass("active");
            } else {
                $(this).closest(".acc").find(".acc__title.active").removeClass("active");
                $(this).addClass("active");
            }
            dropDown.stop(false, true).slideToggle();
            j.preventDefault();
        });
    });

    $(".loadmore-btn").click(function () {
        $(".acc").addClass("show");
        $(".loadmore-btn").hide();
    })




});


document.addEventListener("DOMContentLoaded", function () {
    const links = document.querySelectorAll(".themes_tabing ul li a");
    const tabs = document.querySelectorAll(".tab_item");

    links.forEach(link => {
        link.addEventListener("click", function (e) {
            e.preventDefault();
            links.forEach(l => l.classList.remove("active"));
            tabs.forEach(t => t.classList.remove("active"));
            this.classList.add("active");

            const tabId = this.getAttribute("href").substring(1);
            const targetTab = document.getElementById(tabId);
            if (targetTab) {
                targetTab.classList.add("active");
            }
        });
    });
    document.querySelector(".themes_tabing ul li a.active")?.click();
});



const initialCount = 3;
const incrementCount = 3;
let currentCount = initialCount;

const leftFAQs = document.querySelectorAll('.left-column .faq');
const rightFAQs = document.querySelectorAll('.right-column .faq');
const loadMoreBtn = document.getElementById('loadMoreBtn');

function updateDisplay() {
    leftFAQs.forEach((item, index) => {
        item.style.display = index < currentCount ? 'block' : 'none';
    });
    rightFAQs.forEach((item, index) => {
        item.style.display = index < currentCount ? 'block' : 'none';
    });
    if (currentCount >= Math.max(leftFAQs.length, rightFAQs.length)) {
        loadMoreBtn.textContent = 'Load Less';
    } else {
        loadMoreBtn.textContent = 'Load More';
    }
}

loadMoreBtn.addEventListener('click', () => {
    const maxItems = Math.max(leftFAQs.length, rightFAQs.length);

    if (currentCount >= maxItems) {
        currentCount = initialCount;
    } else {
        currentCount += incrementCount;
    }

    updateDisplay();
});

updateDisplay();
