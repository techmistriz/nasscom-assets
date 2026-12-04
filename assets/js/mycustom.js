$(document).ready(function(){

$(function() {
    $('.tabs-nav a').click(function() {
  
      // Check for active
      $('.tabs-nav li').removeClass('active');
      $(this).parent().addClass('active');
  
      // Display active tab
      let currentTab = $(this).attr('href');
      $('.tabs-content .tab-item').hide();
      $(currentTab).show();
  
      return false;
    });
  });



function fixDiv() {
  var $div = $(".tabs-nav");
  if ($(window).scrollTop() > $div.data("top")) {
      $('.tabs-nav').addClass('stickyelement'); 
  }
  else {
      $('.tabs-nav').removeClass('stickyelement'); 
  }
}


$(".tabs-nav").data("top", $(".tabs-nav").offset().top); 
$(window).scroll(fixDiv);







  $(document).ready(function(){
    $('.tabcontent-slider').slick({
      speed: 600,
      slidesToShow: 2,
      slidesToScroll: 1,
      autoplay: true,
      dots:false,
      autoplaySpeed: 5000,
      centerMode:true,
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
          dots:true,
          autoplaySpeed: 6000,
        }
      }]
    });
  });
});

$('.tabcontent-slider').slick('refresh');

$(".filter_search").click(function(){
  $("#searchfield").slideToggle();
});



let sections = gsap.utils.toArray(".panel");

let scrollTween = gsap.to(sections, {
    xPercent: -100 * (sections.length - 1),
    ease: "none", // <-- IMPORTANT!
    scrollTrigger: {
      trigger: ".container",
      pin: true,
      scrub: 0.1,
      //snap: directionalSnap(1 / (sections.length - 1)),
      end: "+=3000"
    }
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
