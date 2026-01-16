document.addEventListener("DOMContentLoaded", () => {
    const bar = document.querySelector(".progress-bar-fill");
    if (bar) {
        const score = bar.getAttribute("data-score");
        setTimeout(() => {
            bar.style.width = score + "%";
        }, 300);
    }
});
