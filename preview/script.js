/**
 * PRASHVI THE LABEL — LUXURY FASHION E-COMMERCE SCRIPT
 * IntersectionObserver 9:16 Video Lifecycle & Micro-interactions
 */

document.addEventListener('DOMContentLoaded', () => {

    /* ----------------------------------------------------------------------
       1. MEDIA ASSETS CONFIGURATION (Easily customize paths here)
       ---------------------------------------------------------------------- */
    const MEDIA_CONFIG = {
        hero: {
            image: 'assets/hero.jpg',
            video: null // optional 'assets/hero.mp4'
        },
        collections: [
            { title: 'NEW ARRIVALS', image: 'assets/collection-01.jpg', video: 'assets/reel-01.mp4' },
            { title: 'SIGNATURE', image: 'assets/collection-02.jpg', video: 'assets/reel-02.mp4' },
            { title: 'FESTIVE', image: 'assets/collection-03.jpg', video: 'assets/reel-03.mp4' },
            { title: 'BRIDAL', image: 'assets/collection-04.jpg', video: 'assets/reel-04.mp4' }
        ],
        editorial: {
            image: 'assets/edit-banner.jpg',
            video: 'assets/edit-film.mp4'
        },
        lookbook: [
            { title: 'Royal Heritage Anarkali', image: 'assets/lookbook-01.jpg', video: null },
            { title: 'Contemporary Zardozi Lehenga', image: 'assets/lookbook-02.jpg', video: 'assets/lookbook-02.mp4' },
            { title: 'Ivory Hand-embroidered Saree', image: 'assets/lookbook-03.jpg', video: null },
            { title: 'Modern Festive Kurta Set', image: 'assets/lookbook-04.jpg', video: 'assets/lookbook-04.mp4' }
        ],
        social: [
            { type: 'image', image: 'assets/social-01.jpg' },
            { type: 'video', video: 'assets/social-02.mp4', poster: 'assets/social-02.jpg' },
            { type: 'image', image: 'assets/social-03.jpg' },
            { type: 'quote', quote: '"Elegance is not standing out, but being remembered."', author: 'PRASHVI EDITORIAL' },
            { type: 'video', video: 'assets/social-05.mp4', poster: 'assets/social-05.jpg' },
            { type: 'image', image: 'assets/social-06.jpg' },
            { type: 'video', video: 'assets/social-07.mp4', poster: 'assets/social-07.jpg' }
        ]
    };

    /* ----------------------------------------------------------------------
       2. HEADER SCROLL DETECTION (Transparent -> Solid Ivory)
       ---------------------------------------------------------------------- */
    const header = document.querySelector('.main-header');
    
    function handleHeaderScroll() {
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            header.classList.remove('scrolled');
        }
    }

    window.addEventListener('scroll', handleHeaderScroll, { passive: true });
    handleHeaderScroll();

    /* ----------------------------------------------------------------------
       3. INTERSECTION OBSERVER FOR 9:16 VERTICAL VIDEOS
       Plays videos ONLY when they enter the viewport; pauses when leaving.
       ---------------------------------------------------------------------- */
    const videoElements = document.querySelectorAll('video[data-autoplay-visible]');

    const videoObserverOptions = {
        root: null,
        rootMargin: '0px',
        threshold: 0.35 // Video must be 35% visible to autoplay
    };

    const videoObserver = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            const video = entry.target;
            if (entry.isIntersecting) {
                // Play video if supported and ready
                const playPromise = video.play();
                if (playPromise !== undefined) {
                    playPromise.catch(error => {
                        // Autoplay prevented or stream loading fallback
                        console.warn('Autoplay handled gracefully:', error.message);
                    });
                }
            } else {
                if (!video.paused) {
                    video.pause();
                }
            }
        });
    }, videoObserverOptions);

    videoElements.forEach(video => videoObserver.observe(video));

    /* ----------------------------------------------------------------------
       4. VIDEO MODAL / EDITORIAL FILM PLAYER
       ---------------------------------------------------------------------- */
    const videoModal = document.getElementById('videoModal');
    const modalVideo = document.getElementById('modalVideo');
    const closeModalBtn = document.getElementById('closeModalBtn');
    const playFilmBtns = document.querySelectorAll('.play-film-trigger');

    function openModal(videoSrc) {
        if (!videoSrc) return;
        modalVideo.src = videoSrc;
        videoModal.classList.add('active');
        modalVideo.play().catch(e => console.log('Modal play issue:', e));
    }

    function closeModal() {
        videoModal.classList.remove('active');
        modalVideo.pause();
        modalVideo.src = '';
    }

    playFilmBtns.forEach(btn => {
        btn.addEventListener('click', (e) => {
            e.preventDefault();
            const src = btn.getAttribute('data-video-src') || 'assets/edit-film.mp4';
            openModal(src);
        });
    });

    if (closeModalBtn) {
        closeModalBtn.addEventListener('click', closeModal);
    }

    if (videoModal) {
        videoModal.addEventListener('click', (e) => {
            if (e.target === videoModal) closeModal();
        });
    }

    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape' && videoModal && videoModal.classList.contains('active')) {
            closeModal();
        }
    });

    /* ----------------------------------------------------------------------
       5. SMOOTH ANCHOR SCROLLING
       ---------------------------------------------------------------------- */
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            const targetId = this.getAttribute('href');
            if (targetId === '#') return;
            const target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    console.log('PRASHVI THE LABEL Luxury Prototype initialized successfully.');
});
