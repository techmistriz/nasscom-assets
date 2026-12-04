window.addEventListener("scroll", function () {
  var header = document.querySelector(".header-menu");
  if (window.scrollY >= 3) {
    header.classList.add("fixed");
  } else {
    header.classList.remove("fixed");
  }
});


const respToogle = document.querySelector('.resp-toggle');
const menuList = document.querySelector('.menu-items ul');
respToogle.addEventListener('click', function() {
  menuList.classList.add('show');
})

const closBtn = document.querySelector('.close');
closBtn.addEventListener('click', function() {
  menuList.classList.remove('show');
})


const allFaq = document.querySelectorAll('.faq-ques');

allFaq.forEach(function(faq) {
  faq.addEventListener('click', function() {
    allFaq.forEach(function(chi){
      chi.classList.remove("show");
      const nextChi = chi.nextElementSibling;
      if (nextChi) {
        nextChi.classList.remove("show");
      }
    });

    this.classList.add("show");
    const nextChild = this.nextElementSibling;
    if (nextChild) {
      nextChild.classList.toggle("show");
    }
  });
});

