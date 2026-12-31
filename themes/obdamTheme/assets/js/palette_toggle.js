(function () {
    const toggle = document.getElementById('palette-toggle');
    const root = document.documentElement;

    if (!toggle) return;

    // Ocean is the default palette; pressed = Forest engaged
    const isForest = () => root.classList.contains('palette-forest');
    toggle.setAttribute('aria-pressed', String(isForest()));

    toggle.addEventListener('click', () => {
        const forest = !isForest();
        root.classList.toggle('palette-forest', forest);
        toggle.setAttribute('aria-pressed', String(forest));
        localStorage.setItem('palette', forest ? 'forest' : 'ocean');
    });
})();
