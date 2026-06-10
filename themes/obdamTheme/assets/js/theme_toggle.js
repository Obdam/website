const toggle = document.getElementById('theme-toggle');
const root = document.documentElement;

if (toggle) {
    // The button only works with JavaScript, so it ships hidden
    toggle.hidden = false;

    const isDark = () => root.classList.contains('dark-theme');
    toggle.setAttribute('aria-pressed', String(isDark()));

    toggle.addEventListener('click', () => {
        const dark = !isDark();
        root.classList.toggle('dark-theme', dark);
        root.classList.toggle('light-theme', !dark);
        toggle.setAttribute('aria-pressed', String(dark));
        localStorage.setItem('theme', dark ? 'dark' : 'light');
    });
}
