/**
 * PRASHVI THE LABEL — SHOPIFY 2.0 THEME ENGINE
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Header scroll detection
    const header = document.querySelector('.main-header');
    if (header) {
        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                header.classList.add('scrolled');
            } else {
                header.classList.remove('scrolled');
            }
        }, { passive: true });
    }

    // 2. IntersectionObserver for 9:16 vertical videos
    const videoElements = document.querySelectorAll('video[data-autoplay-visible]');
    if (videoElements.length > 0) {
        const videoObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                const video = entry.target;
                if (entry.isIntersecting) {
                    const playPromise = video.play();
                    if (playPromise !== undefined) {
                        playPromise.catch(err => console.log('Autoplay muted stream handled:', err));
                    }
                } else {
                    if (!video.paused) video.pause();
                }
            });
        }, { threshold: 0.35 });

        videoElements.forEach(v => videoObserver.observe(v));
    }

    // 3. Accordion toggle logic
    const accordionHeaders = document.querySelectorAll('.accordion-header');
    accordionHeaders.forEach(header => {
        header.addEventListener('click', () => {
            const item = header.parentElement;
            item.classList.toggle('active');
        });
    });

    // 4. Video Modal player
    const videoModal = document.getElementById('videoModal');
    const modalVideo = document.getElementById('modalVideo');
    const closeModalBtn = document.getElementById('closeModalBtn');
    const playTriggers = document.querySelectorAll('.play-film-trigger');

    playTriggers.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const src = btn.getAttribute('data-video-src');
            if (src && videoModal && modalVideo) {
                modalVideo.src = src;
                videoModal.classList.add('active');
                modalVideo.play().catch(e => console.log(e));
            }
        });
    });

    if (closeModalBtn && videoModal && modalVideo) {
        closeModalBtn.addEventListener('click', () => {
            videoModal.classList.remove('active');
            modalVideo.pause();
        });
    }

    // 5. Drawer Cart Toggle
    const cartTriggers = document.querySelectorAll('[data-cart-toggle]');
    const cartDrawer = document.getElementById('cartDrawer');
    const closeCartBtn = document.getElementById('closeCartBtn');

    cartTriggers.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            if (cartDrawer) cartDrawer.classList.add('active');
        });
    });

    if (closeCartBtn && cartDrawer) {
        closeCartBtn.addEventListener('click', () => cartDrawer.classList.remove('active'));
    }

    console.log('PRASHVI Luxury Theme Engine loaded.');
});
