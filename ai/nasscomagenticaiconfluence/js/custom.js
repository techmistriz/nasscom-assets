document.addEventListener("DOMContentLoaded", function () {
  const toggleBtn = document.querySelector(".headersec__toggle-btn");
  const menu = document.querySelector(".headersec__menu");

  toggleBtn.addEventListener("click", function () {
    toggleBtn.classList.toggle("active");
    menu.classList.toggle("active");
  });

  const trackLinks = document.querySelectorAll(".track-link");

  trackLinks.forEach(function (link) {
    link.addEventListener("click", function () {
      toggleBtn.classList.remove("active");
      menu.classList.remove("active");
    });
  });
});
$(document).ready(function () {
  $(".summitscrollitem").owlCarousel({
    items: 1,
    loop: true,
    margin: 10,
    nav: false,
    dots: false,
    autoplay: true,
    autoplayTimeout: 4000,
    autoplaySpeed: 9000,
    smartSpeed: 9000,
    slideTransition: "linear",
  });
});
$(document).ready(function () {
  $(".supportby__track").owlCarousel({
    loop: true,
    margin: 10,
    nav: false,
    dots: false,
    autoplay: true,
    autoplayTimeout: 3000,
    responsive: {
      0: {
        items: 1,
      },
      600: {
        items: 2,
      },
      1000: {
        items: 4,
      },
    },
  });
});

document.querySelector(".close-btn").addEventListener("click", function () {
  // alert("hi");
  document.querySelector(".alert-msg").style.display = "none";
});
document.querySelector(".close").addEventListener("click", function () {
  // alert("hi");
  document.querySelector(".alert-msg").style.display = "none";
});

// var tab;
// var tabContent;

// window.onload = function () {
//   tabContent = document.getElementsByClassName("tabContent");
//   tab = document.getElementsByClassName("tab");
//   hideTabsContent(1);
// };

// document.getElementById("tabs").onclick = function (event) {
//   var target = event.target;
//   if (target.className == "tab") {
//     for (var i = 0; i < tab.length; i++) {
//       if (target == tab[i]) {
//         showTabsContent(i);
//         break;
//       }
//     }
//   }
// };

// function hideTabsContent(a) {
//   for (var i = a; i < tabContent.length; i++) {
//     tabContent[i].classList.remove("show");
//     tabContent[i].classList.add("hide");
//     tab[i].classList.remove("active");
//   }
// }

// function showTabsContent(b) {
//   if (tabContent[b].classList.contains("hide")) {
//     hideTabsContent(0);
//     tab[b].classList.add("active");
//     tabContent[b].classList.remove("hide");
//     tabContent[b].classList.add("show");
//   }
// }


$(document).ready(function () {
  $(".tabContent").hide();
  $("#developer-content").show();
  $("#developer-tab").addClass("active");
  function activateTab(tabId) {
    $(".tab").removeClass("active");
    $("#" + tabId).addClass("active");
    $(".tabContent").hide();
    $("#" + tabId.replace("-tab", "-content")).show();
  }
  $(".tab").click(function () {
    const tabId = $(this).attr("id");
    activateTab(tabId);
  });
  $(".track-link").click(function (e) {
    e.preventDefault();
    const tabId = $(this).data("tab");
    activateTab(tabId);
    $("html, body").animate(
      {
        scrollTop: $(".tab-box").offset().top - 200,
      },
      400
    );
  });
});
