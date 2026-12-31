const root = document.documentElement;

const save = (name, value) => {
    try {
        localStorage.setItem(name, value);
    } catch {
        // Browsers that block cookies refuse this; the choice then only lasts for this page
    }
};

const connect = (button, isPressed, change) => {
    const showState = () => button.setAttribute('aria-pressed', isPressed());

    button.addEventListener('click', () => {
        change(!isPressed());
        showState();
    });
    showState();
};

connect(
    document.getElementById('theme-toggle'),
    () => root.classList.contains('dark-theme'),
    (isDark) => {
        root.classList.toggle('dark-theme', isDark);
        root.classList.toggle('light-theme', !isDark);
        save('theme', isDark ? 'dark' : 'light');
    },
);

connect(
    document.getElementById('palette-toggle'),
    () => root.classList.contains('palette-forest'),
    (isForest) => {
        root.classList.toggle('palette-forest', isForest);
        save('palette', isForest ? 'forest' : 'ocean');
    },
);
