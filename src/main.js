import './style.css';

// Initialize
const init = () => {
    // 1. Initialize Icons
    if (window.lucide) {
        window.lucide.createIcons();
    }

    // 2. Mobile Menu Logic
    const menuBtn = document.getElementById('mobile-menu-btn');
    const mobileMenu = document.getElementById('mobile-menu');
    const mobileLinks = document.querySelectorAll('.mobile-link');
    let isMenuOpen = false;

    if (menuBtn && mobileMenu) {
        menuBtn.addEventListener('click', () => {
            isMenuOpen = !isMenuOpen;
            
            // Toggle Menu Visibility
            if (isMenuOpen) {
                mobileMenu.classList.remove('translate-x-full');
                // Change icon to X
                menuBtn.innerHTML = '<i data-lucide="x" class="w-8 h-8"></i>';
            } else {
                mobileMenu.classList.add('translate-x-full');
                // Change icon back to Menu
                menuBtn.innerHTML = '<i data-lucide="menu" class="w-8 h-8"></i>';
            }
            
            // Re-render icons for the new X or Menu icon
            if (window.lucide) window.lucide.createIcons();
        });

        // Close menu when a link is clicked
        mobileLinks.forEach(link => {
            link.addEventListener('click', () => {
                isMenuOpen = false;
                mobileMenu.classList.add('translate-x-full');
                menuBtn.innerHTML = '<i data-lucide="menu" class="w-8 h-8"></i>';
                if (window.lucide) window.lucide.createIcons();
            });
        });
    }
};

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
