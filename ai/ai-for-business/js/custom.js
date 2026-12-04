document.addEventListener("DOMContentLoaded", function () {
  /////////////////////////////////////////////////////////////////////////////

  window.addEventListener("scroll", function () {
    const header = document.querySelector("header");
    if (window.scrollY > 50) {
      header.classList.add("header__sticky");
    } else {
      header.classList.remove("header__sticky");
    }

  
  });

  //////////////////////////////////////////////////////////////
  $(".menu-items .resp-toggle").click(function () {
    $(this).next().toggleClass("show");
  });
  $(".menu-items .close").click(function () {
    $(this).parent().toggleClass("show");
  });

  /////////////////////////////////////////////////////////////////////////////
  $(".faq ul li").click(function () {
    if ($(this).find(".faq-ans").hasClass("show")) {
      $(".faq-ans").removeClass("show");
      $(this).children(".faq-ques").removeClass("show");
      $(this).children(".faq-ans").slideUp();
      // alert('if');
    } else {
      $(".faq-ques").removeClass("show");
      $(".faq-ans").slideUp().removeClass("show");
      $(this).children(".faq-ques").addClass("show");
      $(this).children(".faq-ans").slideDown().addClass("show");
    }
  });
  

  /////////////////////////////////////////////////////////////////////////////

  document.querySelectorAll(".header__menu-link").forEach((link) => {
    link.addEventListener("click", function (e) {
      e.preventDefault();

      const targetId = this.getAttribute("href").substring(1); // remove #
      const targetElement = document.getElementById(targetId);

      if (targetElement) {
        const yOffset = -96; // offset up by 100px
        const y =
          targetElement.getBoundingClientRect().top +
          window.pageYOffset +
          yOffset;

        window.scrollTo({
          top: y,
          behavior: "smooth",
        });
      }
    });

    const toggleBtn = document.querySelector(".header__toggle-btn");
    const menuWrapper = document.querySelector(".header__menu-wrapper");
    const closeBtn = document.querySelector(".header__close");

    toggleBtn.addEventListener("click", () => {
      menuWrapper.classList.toggle("active");
    });

    closeBtn.addEventListener("click", () => {
      menuWrapper.classList.remove("active");
    });

    const popup = document.querySelector(".popup");
    const popupClose = document.querySelector(".popup__close");
    popupClose.addEventListener("click", () => {
      popup.classList.add("hide");
    });
  });

  /////////////////////////////////////////////////////////////////////////////

   $(document).ready(function () {
    $(".tabitem").first().addClass("active");
    $(".tabcontent").hide().first().show().addClass("active");

    $(".tabitem").click(function () {
      const index = $(this).index();

      $(".tabitem").removeClass("active");
      $(this).addClass("active");

      $(".tabcontent").removeClass("active").hide();
      $(".tabcontent").eq(index).addClass("active").fadeIn();
    });
  });
});


