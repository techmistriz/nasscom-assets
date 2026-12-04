$(document).ready(function () {
  $(".menu_bar").click(function () {
    $(".main_header").toggleClass("showNavigation");
  });

  window.addEventListener("scroll", function () {
    if (window.scrollY > 100) {
      document.querySelector(".main_header").classList.add("main_header_fixed");
    } else {
      document
        .querySelector(".main_header")
        .classList.remove("main_header_fixed");
    }
  });

  $(".spotlight_slider").owlCarousel({
    loop: true,
    margin: 20,
    nav: true,
    dots: false,
    center: true,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 2,
      },
      1000: {
        items: 2.5,
      },
    },
  });
  $(".initiatives_slider").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      768: {
        items: 2,
      },
      1000: {
        items: 3,
      },
    },
  });
  $(".blogs_slider").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      768: {
        items: 2,
      },
      1000: {
        items: 3,
      },
    },
  });
  $(".resources_slider").owlCarousel({
    loop: true,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 2,
      },
      768: {
        items: 3,
      },
      1000: {
        items: 4,
      },
    },
  });
  $(".first-slider").owlCarousel({
    items: 6,
    margin: 20,
    loop: true,
    autoplay: true,
    nav: false,
    dots: false,
    slideTransition: "linear",
    autoplayTimeout: 2000,
    autoplaySpeed: 2000,
    autoplayHoverPause: true,
    responsive: {
      0: {
        items: 2,
      },
      599: {
        items: 3,
      },
      991: {
        items: 4,
      },
      1200: {
        items: 5,
      },
    },
  });
  $(".contributors").owlCarousel({
    items: 6,
    margin: 20,
    loop: true,
    autoplay: true,
    nav: false,
    dots: false,
    slideTransition: "linear",
    autoplayTimeout: 2000,
    autoplaySpeed: 2000,
    autoplayHoverPause: true,
    responsive: {
      0: {
        items: 2,
      },
      599: {
        items: 3,
      },
      991: {
        items: 4,
      },
      1200: {
        items: 5,
      },
    },
  });
  $(".collaboratorSlider").owlCarousel({
    items: 6,
    margin: 20,
    loop: true,
    autoplay: true,
    nav: false,
    dots: false,
    slideTransition: "linear",
    autoplayTimeout: 2000,
    autoplaySpeed: 2000,
    autoplayHoverPause: true,
    responsive: {
      0: {
        items: 2,
      },
      599: {
        items: 3,
      },
      991: {
        items: 4,
      },
      1200: {
        items: 5,
        
      },
    },
  });
  $(".InitiativesSlider").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 2,
      },
      1024: {
        items: 3,
      },
    },
  });
  $(".OurContributorsSlide").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 2,
      },
      600: {
        items: 3,
      },
      768: {
        items: 4,
      },
      1024: {
        items: 5,
      },
    },
  });
  $(".SecResourcesSlider").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 2,
      },
      1024: {
        items: 3,
      },
      1240: {
        items: 4,
      },
    },
  });
  $(".SecBlogsSlider").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 2,
      },
      1024: {
        items: 3,
      },
    },
  });
  $(".ResponsibleFeatured").owlCarousel({
    loop: false,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 1,
      },
      1024: {
        items: 2,
      },
      1199: {
        items: 3,
      },
    },
  });
  $(".ResponsiblePublications").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      768: {
        items: 2,
      },
      1024: {
        items: 3,
      },
    },
  });
  $(".ResponsibleStakeholders").owlCarousel({
    loop: true,
    margin: 10,
    nav: true,
    dots: false,
    responsive: {
      0: {
        items: 1,
      },
      767: {
        items: 2,
      },
      991: {
        items: 3,
      },
      1201: {
        items: 4,
      },
    },
  });

  $(".SpotlightSlider").owlCarousel({
    loop: true,
    margin: 10,
    nav: false,
    dots: true,
    responsive: {
      0: {
        items: 1,
      },
      768: {
        items: 1,
      },
      992: {
        items: 1,
      },
      1201: {
        items: 1,
      },
    },
  });
  $(".faqTitle").click(function () {
    const $this = $(this);
    const $content = $this.next(".faqContent");

    if ($this.hasClass("active")) {
      $this.removeClass("active");
      $content.slideUp();
    } else {
      $(".faqTitle").removeClass("active");
      $(".faqContent").slideUp();

      $this.addClass("active");
      $content.slideDown();
    }
  });

  $(".stakUl li").click(function () {
    // If this li is already active, remove it
    if ($(this).hasClass("active")) {
      $(this).removeClass("active");
    } else {
      // Otherwise, remove active from others and add to this
      $(".stakUl li").removeClass("active");
      $(this).addClass("active");
    }
  });

  $(".menu-bar").click(function () {
    $(".main-header").toggleClass("showNavigation");
  });
  $(".slick-SecFeaturedLogo").slick({
    speed: 5000,
    autoplay: true,
    autoplaySpeed: 0,
    cssEase: "linear",
    slidesToShow: 4,
    slidesToScroll: 1,
    infinite: true,
    swipeToSlide: true,
    centerMode: true,
    focusOnSelect: true,
    responsive: [
      {
        breakpoint: 1200,
        settings: {
          slidesToShow: 3,
        },
      },
      {
        breakpoint: 768,
        settings: {
          slidesToShow: 2,
        },
      },
    ],
  });

  $("#tabsNav li:first-child").addClass("active");
  $(".tabContent").hide();
  $(".tabContent:first").show();
  $("#tabsNav li").click(function () {
    $("#tabsNav li").removeClass("active");
    $(this).addClass("active");
    $(".tabContent").hide();

    var activeTab = $(this).find("a").attr("href");
    $(activeTab).fadeIn();
    return false;
  });

  function setupStep(stepId, nextStepId, tabIndex) {
    const $step = $(stepId);
    const $questions = $step.find(".QuestionSlide");
    let index = 0;
    function updateQuestion() {
      $questions.removeClass("active");
      $questions.eq(index).addClass("active");
      $step.find("#currentQuestion").text(index + 1);
      $questions.find(".prev-question").prop("disabled", false);
      if (index === 0) {
        $questions.eq(index).find(".prev-question").prop("disabled", true);
      }
      $questions
        .find(".next-question")
        .text(
          index === $questions.length - 1 ? "Finish Step" : "Next Question"
        );
    }

    $step.on("click", ".next-question", function () {
      if (index < $questions.length - 1) {
        index++;
        updateQuestion();
      } else {
        $("#StepProgressTabs li")
          .removeClass("active")
          .eq(tabIndex - 1)
          .addClass("completedStep");
        $step.removeClass("active");
        $(nextStepId).addClass("active");
        $("#StepProgressTabs li").eq(tabIndex).addClass("active");
        if (nextStepId !== "#AssessmentComplete") {
          let finalTab = 2;
          let finalStep = "#AssessmentComplete";
          setupStep(nextStepId, finalStep, finalTab);
        } else {
          $("#StepProgressTabs li").eq(tabIndex).addClass("completedStep");
        }
      }
    });

    $step.on("click", ".prev-question", function () {
      if (index > 0) {
        index--;
        updateQuestion();
      }
    });
    updateQuestion();
  }
  setupStep("#OrganisationalMaturity", "#PractitionerMaturity", 1);
});
