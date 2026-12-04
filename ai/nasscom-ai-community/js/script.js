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

    const listItems = document.querySelectorAll('.Content li');
    const bigImgWrap = document.querySelector('.bigImgWrap');
    const bigImg = document.getElementById('bigImg');

    listItems.forEach(item => {
        item.addEventListener('mouseenter', () => {
            const imgSrc = item.getAttribute('data-img');
            bigImg.src = imgSrc;
            bigImgWrap.style.opacity = 1;
            listItems.forEach(li => {
                li.classList.remove('active', 'deactive');
            });
            item.classList.add('active');
            listItems.forEach(li => {
                if (li !== item) li.classList.add('deactive');
            });
        });
        item.addEventListener('mouseleave', () => {
            bigImgWrap.style.opacity = 0;
            listItems.forEach(li => {
                li.classList.remove('active', 'deactive');
            });
        });
    });

 
document.querySelectorAll('.toggle').forEach(function(span) {
  span.addEventListener('click', function () {
    document.querySelectorAll('.desc').forEach(function(desc) {
      if (desc !== span.parentNode.querySelector('.desc')) {
        desc.classList.remove('open');
      }
    });
    document.querySelectorAll('.toggle').forEach(function(e) {
      if (e !== span) {
        e.classList.remove('show');
      }
    });

  
    const desc = span.parentNode.querySelector('.desc');
    span.classList.toggle('show');
    desc.classList.toggle('open');
  });
});



});