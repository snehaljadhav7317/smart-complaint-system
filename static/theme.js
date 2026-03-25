document.addEventListener('DOMContentLoaded', () => {
    const themeToggle = document.getElementById('themeToggle');
    const body = document.body;

    // 1. Check if the user previously chose dark mode
    if (localStorage.getItem('theme') === 'dark') {
        body.classList.add('dark-theme');
        themeToggle.innerHTML = ' Light Mode';
    }

    // 2. Listen for clicks on the toggle button
    themeToggle.addEventListener('click', () => {
        body.classList.toggle('dark-theme');

        // 3. Update the button text and save the choice to LocalStorage
        if (body.classList.contains('dark-theme')) {
            localStorage.setItem('theme', 'dark');
            themeToggle.innerHTML = ' Light Mode';
        } else {
            localStorage.setItem('theme', 'light');
            themeToggle.innerHTML = ' Dark Mode';
        }
    });
});