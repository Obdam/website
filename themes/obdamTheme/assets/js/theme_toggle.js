const themeToggle = document.getElementById("theme-toggle");
// Check for stored theme preference, otherwise use OS theme preference
const preferredTheme = localStorage.getItem('theme') || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");

if (preferredTheme) {
    document.body.classList.add(preferredTheme + "-theme");
    themeToggle.checked = preferredTheme === "dark";
}

themeToggle.addEventListener('change', () => {
    const isDarkMode = themeToggle.checked;
    document.body.classList.toggle("dark-theme", isDarkMode);
    document.body.classList.toggle("light-theme", !isDarkMode);
    localStorage.setItem('theme', isDarkMode ? "dark" : "light");
});
