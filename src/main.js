import './style.css';

// Initialize Lucide icons
// We wait for DOM content loaded just to be safe, though module is deferred.
const init = () => {
    if (window.lucide) {
        window.lucide.createIcons();
    }

    // Calendly integration
    const startTrialButtons = document.querySelectorAll('a[href="#start-trial"]');
    // Using a demo URL or the user provided one (none provided yet, so placeholder)
    const CALENDLY_URL = 'https://calendly.com/';

    startTrialButtons.forEach(button => {
        button.addEventListener('click', (e) => {
            e.preventDefault();
            if (window.Calendly) {
                window.Calendly.initPopupWidget({
                    url: CALENDLY_URL
                });
            } else {
                console.warn('Calendly widget not loaded yet');
            }
        });
    });
};

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
