const toggle = document.getElementById('theme-toggle');
const root = document.documentElement;

// Sync checkbox with current theme
toggle.checked = root.classList.contains('dark-theme');

toggle.addEventListener('change', () => {
    const isDark = toggle.checked;
    root.classList.replace(
        isDark ? 'light-theme' : 'dark-theme',
        isDark ? 'dark-theme' : 'light-theme'
    );
    localStorage.setItem('theme', isDark ? 'dark' : 'light');
});
