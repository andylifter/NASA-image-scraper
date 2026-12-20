document.addEventListener("DOMContentLoaded", function () {
    const navBtn = document.getElementById("nav-btn");
    const navbar = document.getElementById("navbar");

    if (navBtn && navbar) {
        navBtn.addEventListener("click", function () {
            // Переключаем класс active при клике на бургер
            navbar.classList.toggle("active");
        });
    }
});

