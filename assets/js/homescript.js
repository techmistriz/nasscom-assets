




var header = document.querySelector(".header_home");
var navbarHeight = header.offsetHeight;
var lastScrollTop = 0;

window.onscroll = function() {scrollHide()};

function scrollHide() {
  var st = window.pageYOffset || document.documentElement.scrollTop;
  if (st > lastScrollTop) {
    header.classList.add('hide');
  } else {
    header.classList.remove('hide');
  }
  lastScrollTop = st <= 0 ? 0 : st;
}


$(document).ready(function(){
      $('.scroll-footerslider').slick({
        speed: 600,
        slidesToShow: 2,
        slidesToScroll: 1,
        autoplay: true,
        dots:false,
        autoplaySpeed: 4000,
        variableWidth: true,
        nextArrow: false,
        prevArrow: false,
        responsive: [{
          breakpoint: 1024,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1,
            // centerMode: true,
    
          }
    
        }, {
          breakpoint: 1024,
          settings: {
            slidesToShow: 2,
            slidesToScroll: 1,
            infinite: true,
            autoplay: true,
            autoplaySpeed: 6000,
          }
        },  {
          breakpoint: 767,
          settings: {
            slidesToShow: 1,
            slidesToScroll: 1,
            infinite: true,
            autoplay: true,
            autoplaySpeed: 6000,
          }
        }]
      });
    });


    $(document).ready(function() {
      $('.staycard').on('mouseenter', function() {
        $(this).addClass("active");
        $('.staycard').not(this).addClass("inactive");
      });
    
      $('.staycard').on('mouseleave', function() {
        $(this).removeClass("active");
        $('.staycard').not(this).removeClass("inactive");
      });
    });


$(document).ready(function () {
  let activeTimeout;
  let isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent);

  if (isMobile) {
    // For mobile devices, use click
    $('.videobrick').on('click', function (event) {
      event.preventDefault();
      event.stopPropagation();

      // Clear any existing timeout to avoid conflicts
      clearTimeout(activeTimeout);

      // Remove 'active' from all, then add to clicked element
      $('.videobrick').removeClass('active');
      $(this).addClass('active');

      // Set timeout to remove 'active' after 5 seconds
      let element = $(this);
      activeTimeout = setTimeout(function () {
        element.removeClass('active');
      }, 5000);
    });
  } else {
    // For desktop devices, use hover
    $('.videobrick').hover(
      function () {
        // Mouse enter
        $('.videobrick').removeClass('active');
        $(this).addClass('active');
      },
      function () {
        // Mouse leave (optional if you want to remove 'active' on hover out)
        $(this).removeClass('active');
      }
    );
  }
});



$(document).ready(function() {
  $('.card-block').on('mouseenter', function() {
    $(this).addClass('active');
  });

  $('.card-block').on('mouseleave', function() {
    $(this).removeClass('active');
  });
});

(function () {
    function initMainMenu() {
        const menus = document.querySelectorAll(".mainmenu > ul > li");

        console.log("Main menu items found:", menus.length);

        menus.forEach(function (menu) {
            menu.addEventListener("mouseenter", function () {
                this.classList.add("showdrop");
            });

            menu.addEventListener("mouseleave", function () {
                this.classList.remove("showdrop");
            });
        });
    }

    if (document.readyState === "loading") {
        document.addEventListener("DOMContentLoaded", initMainMenu);
    } else {
        initMainMenu();
    }
})
();