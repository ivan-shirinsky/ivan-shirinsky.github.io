document$.subscribe(function () {
    const article = document.querySelector("article.md-content__inner");
    if (!article) return;

    const tags = article.querySelector(".md-tags");
    if (!tags) return;

    article.appendChild(tags);
    tags.style.marginTop = "2rem";
});
