// Lenis Smooth Scroll Setup
let lenis;
const initLenis = () => {
    if (typeof Lenis !== 'undefined') {
        lenis = new Lenis({
            duration: 1.2,
            easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
            direction: 'vertical',
            gestureDirection: 'vertical',
            smooth: true,
            mouseMultiplier: 1,
            smoothTouch: false,
            touchMultiplier: 2,
            infinite: false,
        });

        function raf(time) {
            lenis.raf(time);
            requestAnimationFrame(raf);
        }
        requestAnimationFrame(raf);
    }
};

// Initial Scroll-based Animations via GSAP ScrollTrigger
const initScrollAnimations = () => {
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;

    // Register ScrollTrigger
    gsap.registerPlugin(ScrollTrigger);

    // Clean up existing triggers to prevent duplicates
    ScrollTrigger.getAll().forEach(trigger => trigger.kill());

    // Parallax Hero Image
    const heroBg = document.querySelector('.hero-bg');
    if (heroBg && document.querySelector('.hero')) {
        gsap.to(heroBg, {
            yPercent: 20,
            ease: "none",
            scrollTrigger: {
                trigger: ".hero",
                start: "top top",
                end: "bottom top",
                scrub: true
            }
        });
    }

    // Fade Up Elements Reveal
    const fadeUpElements = document.querySelectorAll('.fade-up');
    fadeUpElements.forEach((el) => {
        gsap.fromTo(el, 
            { opacity: 0, y: 50 },
            { 
                opacity: 1, 
                y: 0, 
                duration: 1, 
                ease: "power3.out",
                scrollTrigger: {
                    trigger: el,
                    start: "top 85%",
                    toggleActions: "play none none reverse"
                }
            }
        );
    });

    // Image Reveal Scale Effects
    const imageReveals = document.querySelectorAll('.image-reveal img');
    imageReveals.forEach((img) => {
        gsap.fromTo(img,
            { scale: 1.1 },
            {
                scale: 1,
                duration: 1.5,
                ease: "power3.out",
                scrollTrigger: {
                    trigger: img.parentElement,
                    start: "top 85%",
                }
            }
        );
    });

    // Staggered Service Cards Reveal
    if (document.querySelector('.services-grid')) {
        gsap.fromTo('.service-card',
            { opacity: 0, y: 50 },
            {
                opacity: 1,
                y: 0,
                duration: 0.8,
                stagger: 0.15,
                ease: "power3.out",
                scrollTrigger: {
                    trigger: '.services-grid',
                    start: "top 80%",
                }
            }
        );
    }

    // ── About Section Scroll Animations ──
    if (document.querySelector('.about-section')) {

        // Images: slide in from left, right, bottom with stagger
        gsap.fromTo('.about-img-main',
            { opacity: 0, x: -60 },
            { opacity: 1, x: 0, duration: 1.1, ease: "power3.out",
              scrollTrigger: { trigger: '.about-images-wrapper', start: "top 82%" } }
        );
        gsap.fromTo('.about-img-secondary',
            { opacity: 0, x: 60, y: 30 },
            { opacity: 1, x: 0, y: 0, duration: 1.1, delay: 0.2, ease: "power3.out",
              scrollTrigger: { trigger: '.about-images-wrapper', start: "top 82%" } }
        );
        gsap.fromTo('.about-img-accent',
            { opacity: 0, scale: 0.8, y: 20 },
            { opacity: 1, scale: 1, y: 0, duration: 0.9, delay: 0.4, ease: "back.out(1.4)",
              scrollTrigger: { trigger: '.about-images-wrapper', start: "top 82%" } }
        );

        // Badge: pop-in with bounce
        gsap.fromTo('.about-badge',
            { opacity: 0, scale: 0.4, rotation: -15 },
            { opacity: 1, scale: 1, rotation: 0, duration: 0.9, delay: 0.6, ease: "back.out(2)",
              scrollTrigger: { trigger: '.about-images-wrapper', start: "top 80%" } }
        );

        // Text: staggered reveal for each content child
        const aboutTextItems = document.querySelectorAll(
            '.about-content .section-subtitle, .about-content h2, .about-content > p, .about-sub-para, .about-stats, .about-cta-row'
        );
        gsap.fromTo(aboutTextItems,
            { opacity: 0, y: 35 },
            {
                opacity: 1, y: 0, duration: 0.85, stagger: 0.14, ease: "power3.out",
                scrollTrigger: { trigger: '.about-content', start: "top 80%" }
            }
        );

        // Decorative leaves: reveal + continuous float
        document.querySelectorAll('.about-leaf').forEach((leaf, i) => {
            gsap.fromTo(leaf,
                { opacity: 0, scale: 0.7 },
                {
                    opacity: 0.55, scale: 1, duration: 1.6, delay: i * 0.25, ease: "power2.out",
                    scrollTrigger: { trigger: '.about-section', start: "top 75%" },
                    onComplete() {
                        gsap.to(leaf, {
                            y: "-=18", rotation: "+=6",
                            duration: 3.5 + i * 1.2,
                            ease: "sine.inOut", yoyo: true, repeat: -1
                        });
                    }
                }
            );
        });
    }

    // ── Nature Strip Scroll-Fade Reveal ──
    const natureStrips = document.querySelectorAll('.nature-strip');
    if (natureStrips.length && typeof IntersectionObserver !== 'undefined') {
        const nsObserver = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.classList.add('ns-visible');
                    nsObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.05 });
        natureStrips.forEach(strip => nsObserver.observe(strip));
    } else {
        // Fallback: show immediately
        natureStrips.forEach(s => s.classList.add('ns-visible'));
    }

    // ── FAQ Accordion Logic ──
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        const btn = item.querySelector('.faq-question');
        const answer = item.querySelector('.faq-answer');
        
        btn.addEventListener('click', () => {
            const isActive = item.classList.contains('active');
            
            // Close all others
            faqItems.forEach(otherItem => {
                otherItem.classList.remove('active');
                otherItem.querySelector('.faq-answer').style.maxHeight = null;
            });

            // If it wasn't active, open it
            if (!isActive) {
                item.classList.add('active');
                answer.style.maxHeight = answer.scrollHeight + "px";
            }
        });
    });
};

// Hero Slider Initialization
const initHeroSlider = () => {
    const sliderSection = document.querySelector('.hero-slider-section');
    if (!sliderSection) return;

    const slides = document.querySelectorAll('.hero-slide');
    const dotsContainer = document.querySelector('.slider-dots-container');
    if (slides.length === 0) return;

    let currentSlide = 0;
    let isAnimating = false;
    let slideInterval;

    // Build dots
    if (dotsContainer) {
        dotsContainer.innerHTML = '';
        slides.forEach((_, index) => {
            const dot = document.createElement('div');
            dot.className = `slider-dot ${index === 0 ? 'active' : ''}`;
            dot.addEventListener('click', () => goToSlide(index));
            dotsContainer.appendChild(dot);
        });
    }

    const dots = document.querySelectorAll('.slider-dot');

    // Utility: Split text into spans for animation
    // IMPORTANT: Uses textContent (not innerText) so it works on visibility:hidden slides
    const splitText = (selector, type = 'char') => {
        const els = document.querySelectorAll(selector);
        els.forEach(el => {
            if (el.dataset.splitted) return;
            const text = el.textContent.trim(); // textContent works on hidden elements
            if (!text) return; // safety guard
            el.innerHTML = '';
            el.style.opacity = '1'; // parent is always visible
            if (type === 'char') {
                text.split('').forEach(char => {
                    const span = document.createElement('span');
                    span.className = 'char';
                    span.textContent = char === ' ' ? '\u00a0' : char; // use unicode nbsp
                    el.appendChild(span);
                });
            } else if (type === 'word') {
                text.split(' ').forEach((word, i, arr) => {
                    const span = document.createElement('span');
                    span.className = 'word';
                    span.textContent = i < arr.length - 1 ? word + '\u00a0' : word;
                    el.appendChild(span);
                });
            }
            el.dataset.splitted = 'true';
        });
    };

    // Pre-split texts (runs on hidden slides using textContent — no blank text bug)
    splitText('.anim-split-text', 'char');
    splitText('.anim-stagger-word', 'word');

    const animateSlideIn = (index) => {
        if (typeof gsap === 'undefined') return;
        
        const slide = slides[index];
        const bg = slide.querySelector('.hero-slide-bg');
        const leaf = slide.querySelector('.floating-leaf');
        
        // Cinematic background animation (Ken Burns)
        if (bg) {
            gsap.fromTo(bg, { scale: 1.1, xPercent: -2, yPercent: -2 }, { scale: 1, xPercent: 0, yPercent: 0, duration: 8, ease: "sine.out" });
        }
        
        // Leaf float animation
        if (leaf) {
            const rotStr = window.getComputedStyle(leaf).transform;
            let rot = 0;
            // Simple extraction for visual effect, GSAP handles relative properly
            gsap.fromTo(leaf, 
                { y: 50, opacity: 0, rotation: "-=15" },
                { y: 0, opacity: 0.8, rotation: "+=15", duration: 2.5, ease: "power2.out" }
            );
            // Continuous floating
            gsap.to(leaf, {
                y: "-=20",
                rotation: "+=5",
                duration: 4,
                ease: "sine.inOut",
                yoyo: true,
                repeat: -1,
                delay: 2.5
            });
        }

        // Unique Text Animations
        const fadeUp = slide.querySelector('.anim-fade-up');
        if (fadeUp) {
            gsap.fromTo(fadeUp, { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 1.2, delay: 0.5, ease: "power3.out" });
        }

        const splitTextAnim = slide.querySelector('.anim-split-text');
        if (splitTextAnim) {
            const chars = splitTextAnim.querySelectorAll('.char');
            gsap.fromTo(chars, { opacity: 0, y: 20, rotationX: -90 }, { opacity: 1, y: 0, rotationX: 0, duration: 0.8, stagger: 0.03, delay: 0.5, ease: "back.out(1.7)" });
        }

        const zoomFade = slide.querySelector('.anim-zoom-fade');
        if (zoomFade) {
            gsap.fromTo(zoomFade, { opacity: 0, scale: 0.8 }, { opacity: 1, scale: 1, duration: 1.5, delay: 0.5, ease: "expo.out" });
        }

        const staggerWord = slide.querySelector('.anim-stagger-word');
        if (staggerWord) {
            const words = staggerWord.querySelectorAll('.word');
            gsap.fromTo(words, { opacity: 0, x: -20 }, { opacity: 1, x: 0, duration: 0.8, stagger: 0.1, delay: 0.5, ease: "power2.out" });
        }
        
        // Button reveal
        const btn = slide.querySelector('.slide-btn');
        if (btn) {
            gsap.fromTo(btn, { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.8, delay: 1.2, ease: "power2.out" });
        }
        
        // Subtitle reveal
        const subtitle = slide.querySelector('.hero-subtitle');
        if (subtitle) {
            gsap.fromTo(subtitle, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.6, delay: 0.3, ease: "power2.out" });
        }
    };

    const goToSlide = (index) => {
        if (isAnimating || currentSlide === index) return;
        isAnimating = true;

        clearInterval(slideInterval);

        const outgoing = slides[currentSlide];
        const incoming = slides[index];

        if (dots.length > 0) {
            dots[currentSlide].classList.remove('active');
            dots[index].classList.add('active');
        }

        incoming.classList.add('active');
        
        setTimeout(() => {
            outgoing.classList.remove('active');
            isAnimating = false;
            currentSlide = index;
            startAutoplay();
        }, 1500);

        animateSlideIn(index);
    };

    const nextSlide = () => {
        let next = currentSlide + 1;
        if (next >= slides.length) next = 0;
        goToSlide(next);
    };

    const startAutoplay = () => {
        clearInterval(slideInterval);
        slideInterval = setInterval(nextSlide, 6000);
    };

    animateSlideIn(currentSlide);
    startAutoplay();
};

// Initial Page Loader Animation
const initLoader = () => {
    const loader = document.getElementById('loader');
    const loaderText = document.querySelector('.loader-text');
    
    if (loader && loaderText && typeof gsap !== 'undefined') {
        const tl = gsap.timeline();
        
        tl.to(loaderText, {
            opacity: 1,
            y: 0,
            duration: 0.8,
            ease: "power3.out"
        })
        .to(loaderText, {
            opacity: 0,
            y: -20,
            duration: 0.6,
            delay: 0.3,
            ease: "power3.in"
        })
        .to(loader, {
            yPercent: -100,
            duration: 0.8,
            ease: "expo.inOut",
            onComplete: () => {
                // Initialize all page controls and scripts
                initAllPageFeatures();
            }
        });
    } else {
        if (loader) {
            loader.style.display = 'none';
        }
        initAllPageFeatures();
    }
};

// Header Sticky Scroll Effect
const initHeaderScroll = () => {
    const header = document.querySelector('header');
    if (header) {
        // Initial check in case they reload scrolled down
        if (window.scrollY > 50) {
            header.classList.add('scrolled');
        } else {
            // Only remove if it's the home page (which starts clear)
            if (window.location.pathname.endsWith('index.html') || window.location.pathname === '/' || window.location.pathname.split('/').pop() === '') {
                header.classList.remove('scrolled');
            } else {
                header.classList.add('scrolled');
            }
        }

        window.addEventListener('scroll', () => {
            if (window.scrollY > 50) {
                header.classList.add('scrolled');
            } else {
                if (window.location.pathname.endsWith('index.html') || window.location.pathname === '/' || window.location.pathname.split('/').pop() === '') {
                    header.classList.remove('scrolled');
                }
            }
        });
    }
};

// Mobile Hamburger Menu Toggle
const initMobileMenu = () => {
    const menuBtn = document.querySelector('.menu-toggle');
    const navLinks = document.querySelector('.nav-links');
    if (menuBtn && navLinks) {
        menuBtn.addEventListener('click', () => {
            if (navLinks.style.display === 'flex') {
                navLinks.style.display = 'none';
            } else {
                navLinks.style.display = 'flex';
                navLinks.style.flexDirection = 'column';
                navLinks.style.position = 'absolute';
                navLinks.style.top = '100%';
                navLinks.style.left = '0';
                navLinks.style.width = '100%';
                navLinks.style.background = 'rgba(13, 51, 25, 0.98)';
                navLinks.style.padding = '2rem';
                navLinks.style.gap = '1.5rem';
                navLinks.style.boxShadow = '0 10px 30px rgba(0,0,0,0.15)';
            }
        });

        // Hide when resized above mobile breakpoint
        window.addEventListener('resize', () => {
            if (window.innerWidth > 768) {
                navLinks.style.display = '';
                navLinks.style.position = '';
                navLinks.style.width = '';
                navLinks.style.background = '';
                navLinks.style.padding = '';
                navLinks.style.flexDirection = '';
            }
        });
    }
};

// Before/After Image Drag Slider Logic
const initBeforeAfterSlider = () => {
    const slider = document.querySelector('.before-after-slider');
    if (!slider) return;

    const container = slider.querySelector('.after-image-container');
    const image = slider.querySelector('.after-image');
    const handle = slider.querySelector('.slider-handle');

    const updateSliderDimensions = () => {
        const sliderWidth = slider.offsetWidth;
        if (image && sliderWidth > 0) {
            image.style.width = sliderWidth + 'px';
        }
    };

    updateSliderDimensions();
    window.addEventListener('resize', updateSliderDimensions);
    if (image) {
        image.addEventListener('load', updateSliderDimensions);
    }
    setTimeout(updateSliderDimensions, 100);
    setTimeout(updateSliderDimensions, 500);
    setTimeout(updateSliderDimensions, 1000);

    const setPosition = (x) => {
        const rect = slider.getBoundingClientRect();
        let posX = x - rect.left;
        const width = rect.width;
        
        // Clamp bounds
        if (posX < 0) posX = 0;
        if (posX > width) posX = width;

        const pct = (posX / width) * 100;
        if (container) container.style.width = pct + '%';
        if (handle) handle.style.left = pct + '%';
    };

    let isDragging = false;

    slider.addEventListener('mousedown', (e) => {
        isDragging = true;
        setPosition(e.clientX);
    });

    window.addEventListener('mousemove', (e) => {
        if (!isDragging) return;
        setPosition(e.clientX);
    });

    window.addEventListener('mouseup', () => {
        isDragging = false;
    });

    // Touch Support
    slider.addEventListener('touchstart', (e) => {
        isDragging = true;
        setPosition(e.touches[0].clientX);
    });

    window.addEventListener('touchmove', (e) => {
        if (!isDragging) return;
        setPosition(e.touches[0].clientX);
    });

    window.addEventListener('touchend', () => {
        isDragging = false;
    });
};

// Testimonials Slider Pagination
let activeSlideIndex = 0;
window.setSlide = (index) => {
    const slider = document.querySelector('.testimonial-slider');
    const slides = document.querySelectorAll('.testimonial-slide');
    const dots = document.querySelectorAll('.testi-dot');
    
    if (!slider || slides.length === 0) return;

    // Wrap around bounds
    if (index >= slides.length) index = 0;
    if (index < 0) index = slides.length - 1;

    activeSlideIndex = index;

    // Shift slider
    slider.style.transform = `translateX(-${index * 100}%)`;

    // Swap active classes
    slides.forEach((slide, i) => {
        if (i === index) slide.classList.add('active');
        else slide.classList.remove('active');
    });

    dots.forEach((dot, i) => {
        if (i === index) dot.classList.add('active');
        else dot.classList.remove('active');
    });
};

// Accordion FAQ Panel Toggling
window.toggleFaq = (questionEl) => {
    const item = questionEl.parentElement;
    const answer = item.querySelector('.faq-answer');
    
    if (!item || !answer) return;

    const isActive = item.classList.contains('active');

    // Close all other items
    document.querySelectorAll('.faq-item').forEach(otherItem => {
        otherItem.classList.remove('active');
        const otherAnswer = otherItem.querySelector('.faq-answer');
        if (otherAnswer) otherAnswer.style.maxHeight = '0px';
    });

    if (!isActive) {
        item.classList.add('active');
        answer.style.maxHeight = answer.scrollHeight + 'px';
    } else {
        item.classList.remove('active');
        answer.style.maxHeight = '0px';
    }
};

// Lightbox Modal for Photo Gallery
window.openLightbox = (galleryItemEl) => {
    const lightbox = document.getElementById('lightbox');
    const lightboxImg = document.getElementById('lightbox-img');
    const lightboxCaption = document.getElementById('lightbox-caption');
    const clickedImg = galleryItemEl.querySelector('img');

    if (lightbox && lightboxImg && clickedImg) {
        lightboxImg.src = clickedImg.src;
        if (lightboxCaption) {
            lightboxCaption.textContent = clickedImg.alt || "GREENWORLD Creation";
        }
        lightbox.style.display = 'block';
        if (lenis) lenis.stop(); // Stop scroll while viewing
    }
};

window.closeLightbox = () => {
    const lightbox = document.getElementById('lightbox');
    if (lightbox) {
        lightbox.style.display = 'none';
        if (lenis) lenis.start();
    }
};

// Multi-step Proposal form page switcher
window.nextStep = (stepNumber) => {
    const steps = document.querySelectorAll('.quote-step');
    steps.forEach(step => {
        step.style.display = 'none';
        step.classList.remove('active');
    });

    const targetStep = document.getElementById(`step-${stepNumber}`);
    if (targetStep) {
        targetStep.style.display = 'block';
        setTimeout(() => targetStep.classList.add('active'), 50);
    }
};

// Client-side Page transitions & AJAX SPA logic
const initPageTransitions = () => {
    const links = document.querySelectorAll('a[href$=".html"]');
    links.forEach(link => {
        // Skip external, target="_blank", or anchors
        const isExternal = link.getAttribute('target') === '_blank' || 
                           (link.href.startsWith('http') && !link.href.includes(window.location.host));
        
        if (isExternal) return;

        // Prevent duplicate listener binding
        link.removeEventListener('click', handleTransitionClick);
        link.addEventListener('click', handleTransitionClick);
    });
};

const handleTransitionClick = (e) => {
    e.preventDefault();
    const targetUrl = e.currentTarget.href;
    
    // Close mobile menu if open
    const navLinks = document.querySelector('.nav-links');
    if (navLinks) {
        navLinks.style.display = '';
        navLinks.style.position = '';
        navLinks.style.width = '';
        navLinks.style.background = '';
        navLinks.style.padding = '';
        navLinks.style.flexDirection = '';
    }

    // Animate curtain up
    const loader = document.getElementById('loader');
    const loaderText = document.querySelector('.loader-text');
    
    if (loader && typeof gsap !== 'undefined') {
        gsap.killTweensOf(loader);
        gsap.killTweensOf(loaderText);

        const tl = gsap.timeline({
            onComplete: () => {
                loadAJAXPage(targetUrl);
            }
        });

        gsap.set(loader, { yPercent: 100 });
        gsap.set(loaderText, { opacity: 0, y: 20 });

        tl.to(loader, {
            yPercent: 0,
            duration: 0.6,
            ease: "power4.inOut"
        }).to(loaderText, {
            opacity: 1,
            y: 0,
            duration: 0.3
        }, "-=0.2");
    } else {
        window.location.href = targetUrl;
    }
};

const loadAJAXPage = async (url) => {
    try {
        const response = await fetch(url);
        if (!response.ok) throw new Error("Fetch failed");
        
        const html = await response.text();
        const parser = new DOMParser();
        const doc = parser.parseFromString(html, 'text/html');

        // Swap Content
        const currentMain = document.querySelector('main');
        const newMain = doc.querySelector('main');
        if (currentMain && newMain) {
            currentMain.innerHTML = newMain.innerHTML;
            currentMain.className = newMain.className;
        }

        // Swap Page Title
        document.title = doc.title;

        // Handle navigation classes styling
        const path = url.split('/').pop() || 'index.html';
        document.querySelectorAll('.nav-links a').forEach(a => {
            const aPath = a.getAttribute('href');
            if (aPath === path) {
                a.classList.add('active');
            } else {
                a.classList.remove('active');
            }
        });

        // Set navbar scrolled class state depending on home vs subpages
        const header = document.querySelector('header');
        if (header) {
            if (path === 'index.html' || path === '') {
                if (window.scrollY <= 50) header.classList.remove('scrolled');
            } else {
                header.classList.add('scrolled');
            }
        }

        // Scroll to top instantly
        window.scrollTo(0, 0);
        if (lenis) lenis.scrollTo(0, { immediate: true });

        // Update history
        window.history.pushState(null, '', url);

        // Animate curtain out
        const loader = document.getElementById('loader');
        const loaderText = document.querySelector('.loader-text');
        if (loader && typeof gsap !== 'undefined') {
            const tl = gsap.timeline({
                onComplete: () => {
                    // Rebind events to newly injected DOM links
                    initPageTransitions();
                    initScrollAnimations();
                    initBeforeAfterSlider();
                    initHeroSlider();
                    initClientDetails();
                }
            });

            tl.to(loaderText, {
                opacity: 0,
                y: -20,
                duration: 0.3
            }).to(loader, {
                yPercent: -100,
                duration: 0.6,
                ease: "power4.inOut"
            }, "-=0.1");
        } else {
            if (loader) loader.style.display = 'none';
            initPageTransitions();
            initScrollAnimations();
            initBeforeAfterSlider();
            initHeroSlider();
            initClientDetails();
        }

    } catch (err) {
        console.warn("AJAX fail, fallback to native navigation", err);
        window.location.href = url;
    }
};

// Client Details Dynamic Population
const initClientDetails = () => {
    console.log("initClientDetails: started");
    const cdContainer = document.querySelector('.client-details-section');
    console.log("initClientDetails: cdContainer =", cdContainer);
    if (!cdContainer) return;

    const urlParams = new URLSearchParams(window.location.search);
    let clientKey = urlParams.get('client');
    
    const clientData = {
        ananda: {
            name: "Ananda Devanagari",
            subtitle: "Acoustic Botanical Courtyard",
            category: "dining",
            location: "Jubilee Hills, Hyderabad",
            completion: "November 2025",
            size: "18,000 Sq. Ft.",
            services: ["Botanical Consulting", "Acoustic Insulation", "Vertical Courtyard Gardens", "Custom Drip Irrigation"],
            description: "Designed as an urban sanctuary within Hyderabad's bustling luxury corridor, Ananda Devanagari represents a masterclass in acoustic biophilic design. The main challenge was to shield the central courtyard from surrounding urban sound while honoring the traditional Devanagari aesthetic. GREENWORLD developed a multi-tiered vertical planting system using broad-leaved Ficus, dense schefflera, and sound-absorbing ferns. The result is a cooling, serene microclimate with natural acoustic barriers.",
            testimonial: {
                quote: "GREENWORLD transformed our courtyard into a living oasis. The acoustic difference is night and day.",
                author: "Pradeep Rao, Founder, Ananda Devanagari"
            },
            images: [
                "assets/images/clients/ananda_space_1.jpg",
                "assets/images/clients/ananda_space_2.jpg",
                "assets/images/clients/ananda_space_3.jpg",
                "assets/images/clients/ananda_space_4.jpg"
            ],
            logo: "assets/images/clients/ananda_logo.jpg"
        },
        firewater: {
            name: "Firewater Neo Bar",
            subtitle: "Rooftop Biophilic Lounge",
            category: "dining",
            location: "Hitech City, Hyderabad",
            completion: "October 2025",
            size: "14,500 Sq. Ft.",
            services: ["Rooftop Landscaping", "Biophilic Lighting Integration", "Cascading Ivy Installations", "Wind-Resistant Flora Selection"],
            description: "Firewater Neo Bar required a luxurious, high-impact biophilic lounge on its signature rooftop. The design needed to withstand strong wind pressures at high elevation while creating a cozy, tropical outdoor atmosphere. GREENWORLD installed structural metal pergolas draped with cascading English Ivy, supported by robust vertical plant columns featuring species like Philodendron and Monstera. Integrated low-voltage LED uplighting creates a dramatic, premium nocturnal dining ambiance.",
            testimonial: {
                quote: "Our guests are constantly wowed by the rooftop greenery. The design is both beautiful and highly resilient.",
                author: "Siddharth Reddy, Managing Director"
            },
            images: [
                "assets/images/clients/firewater_space_1.jpg",
                "assets/images/clients/firewater_space_2.jpg",
                "assets/images/clients/firewater_space_3.jpg",
                "assets/images/clients/firewater_space_4.jpg"
            ],
            logo: "assets/images/clients/firewater_logo.jpg"
        },
        happyyard: {
            name: "The Happy Yard",
            subtitle: "Open-Air Dining Deck",
            category: "dining",
            location: "Financial District, Hyderabad",
            completion: "August 2025",
            size: "11,200 Sq. Ft.",
            services: ["Perimeter Privacy Hedges", "Ornamental Tree Placement", "Decorative Rockwork", "Outdoor Lighting Design"],
            description: "The Happy Yard is an open-air culinary deck situated in the heart of the financial district. The goal was to provide dining privacy and reduce noise levels from adjacent roads. We implemented dense borders of premium bamboo and conifers, coupled with statement ornamental trees like Plumeria Alba. This natural screening shields the seating zones, creating a private forest-like dining escape in the midst of corporate high-rises.",
            testimonial: {
                quote: "We wanted a sanctuary where families can dine in nature. GREENWORLD delivered exactly that.",
                author: "Manish Verma, Co-Owner"
            },
            images: [
                "assets/images/clients/happyyard_space_2.jpg",
                "assets/images/clients/happyyard_space_1.jpg",
                "assets/images/clients/happyyard_space_3.jpg"
            ],
            logo: "assets/images/clients/happyyard_logo.jpg"
        },
        feu: {
            name: "Feu Dessert Bar",
            subtitle: "Terracotta Courtyard Oasis",
            category: "dining",
            location: "Jubilee Hills, Hyderabad",
            completion: "June 2025",
            size: "8,500 Sq. Ft.",
            services: ["Planter Customization", "Tropical Foliage Design", "Brick Architecture Integration", "Architectural Accents"],
            description: "Feu Dessert Bar's beautiful terracotta brick architecture demanded a clean, minimalist landscaping approach that wouldn't clutter the structural geometry. GREENWORLD selected architectural plants with strong silhouettes, including Dracaena Draco, large-leaf Monsteras, and elegant palms. Custom terracotta planters were crafted to merge seamlessly with the wall textures, establishing a refined, cohesive outdoor aesthetic.",
            testimonial: {
                quote: "The plant selection perfectly highlights our brick architecture. It's a gorgeous, photogenic space.",
                author: "Neeraja Gupta, Proprietor"
            },
            images: [
                "assets/images/clients/feu_space_2.jpg",
                "assets/images/clients/feu_space_1.jpg"
            ],
            logo: null
        },
        terrai: {
            name: "Terrài Cafe",
            subtitle: "Mediterranean Patio Entry",
            category: "dining",
            location: "Kavuri Hills, Hyderabad",
            completion: "September 2025",
            size: "6,200 Sq. Ft.",
            services: ["Mediterranean Flora Curation", "Cascading Creepers", "Entrance Archway Greenery", "Soil Substrate Engineering"],
            description: "Terrài Cafe brings Mediterranean charm to Hyderabad. The landscape design features olive-toned foliage, rosemary borders, and cascading Bougainvillea arches that drape the entrance. The soil substrate was engineered to mimic Mediterranean arid conditions, ensuring the curated flora thrives with minimal water consumption while retaining its lush, resort-like appeal.",
            testimonial: {
                quote: "The entrance landscape makes our customers feel like they've stepped into Southern Europe.",
                author: "Ananth Sen, Founder"
            },
            images: [
                "assets/images/clients/terrai_space_1.jpg"
            ],
            logo: null
        },
        jamun: {
            name: "Jamun Hyderabad",
            subtitle: "Glasshouse Courtyard Garden",
            category: "dining",
            location: "Jubilee Hills, Hyderabad",
            completion: "December 2025",
            size: "16,000 Sq. Ft.",
            services: ["Tropical Glasshouse Curation", "Indoor Vine Trailing", "Soil Aeration Systems", "Humidification Integration"],
            description: "Jamun is celebrated for its regional recipes and stunning glass-covered greenhouse dining room. GREENWORLD was tasked with installing a complete tropical understory. We selected high-humidity loving plants, trailing pothos, and large Heliconias to frame the signature pink walls. A custom sub-soil aeration system was implemented to manage soil health under the slate flooring, keeping the indoor garden vibrant and healthy.",
            testimonial: {
                quote: "Dining under the green canopy at Jamun is an experience our guests cherish. Outstanding execution.",
                author: "Chef Amit, Culinary Director"
            },
            images: [
                "assets/images/clients/jamun_space_1.jpg",
                "assets/images/clients/jamun_space_2.jpg",
                "assets/images/clients/jamun_space_3.jpg",
                "assets/images/clients/jamun_space_4.jpg",
                "assets/images/clients/jamun_space_5.jpg",
                "assets/images/clients/jamun_space_6.jpg"
            ],
            logo: "assets/images/clients/jamun_logo.jpg"
        },
        telusa: {
            name: "Telusa Kitchen & Bar",
            subtitle: "Heritage Dining Foliage",
            category: "dining",
            location: "Madhapur, Hyderabad",
            completion: "July 2025",
            size: "22,000 Sq. Ft.",
            services: ["Vertical Green Walls", "Hanging Garlands", "Acoustic Buffering", "Automated Irrigation Systems"],
            description: "Telusa combines heritage Telugu architecture with premium dining. The expansive spaces needed visual partition and organic warmth. GREENWORLD installed a sequence of vertical living walls and overhead suspended green grids featuring cascading ivy and pothos. This structure serves as a natural acoustic buffer, breaking up sound reflections and softening the rustic stone and wood textures.",
            testimonial: {
                quote: "GREENWORLD designed a vertical wonderland that adds immense character and warmth to Telusa.",
                author: "K. R. Rao, Chairman"
            },
            images: [
                "assets/images/clients/telusa_space_2.jpg",
                "assets/images/clients/telusa_space_1.jpg",
                "assets/images/clients/telusa_space_3.jpg",
                "assets/images/clients/telusa_space_4.jpg",
                "assets/images/clients/telusa_space_5.jpg"
            ],
            logo: "assets/images/clients/telusa_logo.jpg"
        },
        vaayu: {
            name: "Halcon Vaayu",
            subtitle: "Premium Agro-Forestry Estate",
            category: "farmlands",
            location: "Shankarpally, Hyderabad",
            completion: "May 2025",
            size: "4.5 Acres",
            services: ["Agro-Forestry Layout", "Drip Irrigation Networks", "Windbreaks & Shelterbelts", "Organic Soil Enrichment"],
            description: "Halcon Vaayu is a premium sustainable estate combining luxury living with commercial agro-forestry. GREENWORLD developed a master plan featuring structural timber tree zones, fruit orchards, and dense shelterbelts to shield the inner villas from strong winds. A state-of-the-art automated drip irrigation network was laid out, reducing water loss by 40% while ensuring optimal soil moisture across the property.",
            testimonial: {
                quote: "The layout is a perfect blend of commercial agro-forestry and luxury farm resort. Exceptionally planned.",
                author: "Vikram Halcon, Director"
            },
            images: [
                "assets/images/clients/vaayu_space_2.jpg",
                "assets/images/clients/vaayu_space_1.jpg",
                "assets/images/clients/vaayu_space_3.jpg",
                "assets/images/clients/vaayu_space_4.jpg",
                "assets/images/clients/vaayu_space_5.jpg",
                "assets/images/clients/vaayu_space_6.jpg"
            ],
            logo: "assets/images/clients/vaayu_logo.jpg"
        },
        gardens: {
            name: "Private Estate Gardens",
            subtitle: "Manicured Residential Lawns",
            category: "gardens",
            location: "Gandipet, Hyderabad",
            completion: "March 2025",
            size: "3.2 Acres",
            services: ["Premium Turf Installation", "Custom Shrub Sculptures", "Flagstone Walkways", "Seasonal Flower Curation"],
            description: "This private estate in Gandipet overlooking the lake requested a landscape that rivals world-class luxury resorts. GREENWORLD laid out rolling lawns of premium Bermuda grass, framed by hand-crafted stone walkways and dynamic seasonal flower beds. Elegant topiary and custom shrub sculptures create architectural layers, forming a seamless visual transition to the infinity pool and lake beyond.",
            testimonial: {
                quote: "Our estate feels like a five-star private resort. The attention to detail in the lawn work is supreme.",
                author: "Dr. K. Srinivas, Homeowner"
            },
            images: [
                "assets/images/clients/garden_space_2.jpg",
                "assets/images/clients/garden_space_1.jpg",
                "assets/images/clients/garden_space_3.jpg"
            ],
            logo: null
        },
        communities: {
            name: "Infra & Constructions Villas",
            subtitle: "Shared Ecological Parks",
            category: "gardens",
            location: "Kokapet, Hyderabad",
            completion: "January 2026",
            size: "6.5 Acres",
            services: ["Ecological Park Design", "Community Walkway Greenery", "Native Flora Selection", "Stormwater Swales"],
            description: "For this luxury villa development, the goal was to craft a shared park system that enhances ecological biodiversity while providing premium recreation zones. GREENWORLD integrated native flowering trees, oxygen-rich groves, and bioswales to manage rainwater runoff naturally. Meandering pedestrian greenways connecting the villas create a walkable, green community network.",
            testimonial: {
                quote: "GREENWORLD's ecological park design is a key selling point for our premium villa community.",
                author: "R. K. Chowdary, VP Projects"
            },
            images: [
                "assets/images/clients/villa_space_2.jpg",
                "assets/images/clients/villa_space_1.jpg",
                "assets/images/clients/villa_space_3.jpg",
                "assets/images/clients/villa_space_4.jpg",
                "assets/images/clients/villa_space_5.jpg",
                "assets/images/clients/villa_space_6.jpg",
                "assets/images/clients/villa_space_7.jpg"
            ],
            logo: "assets/images/clients/infra_logo.jpg"
        },
        hakims: {
            name: "Hakim's Aalim",
            subtitle: "Biophilic Salon Lounge",
            category: "commercial",
            location: "Banjara Hills, Hyderabad",
            completion: "October 2025",
            size: "4,200 Sq. Ft.",
            services: ["Indoor Air-Purifying Flora", "Monstera & Fern Curation", "Accent Wall Greenery", "Custom Indoor Lighting"],
            description: "The legendary hair lounge Hakim's Aalim wanted to integrate biophilic luxury into their premium styling salon. GREENWORLD selected air-purifying indoor plants that thrive under controlled lighting conditions, such as Monstera Deliciosa, Snake Plants, and Boston Ferns. Strategically placed indoor plant columns and green walls elevate the aesthetic, promoting a calm, relaxing environment for customers.",
            testimonial: {
                quote: "The indoor plants have added a fresh, premium vibe to our salon. Our clients absolutely love it.",
                author: "Aalim Hakim, Founder"
            },
            images: ["assets/images/indoor_plants_1779252871509.png"],
            logo: null
        },
        synergy: {
            name: "Synergy Universal",
            subtitle: "Biophilic Headquarters Landscape",
            category: "commercial",
            location: "Gachibowli Corporate Zone, Hyderabad",
            completion: "September 2025",
            size: "45,000 Sq. Ft.",
            services: ["Corporate Campus Landscaping", "Biophilic Office Integration", "Reflecting Pool Greenery", "Low-Maintenance Groundcovers"],
            description: "Synergy Universal's corporate headquarters was designed with worker well-being in mind. GREENWORLD implemented an expansive campus landscape integrating biophilic courtyards, quiet outdoor breakout spaces, and reflecting pool surrounds. The plant palette focuses on low-maintenance evergreen groundcovers and shade-giving native trees to keep the campus green year-round with efficient water usage.",
            testimonial: {
                quote: "Our campus landscape promotes productivity and well-being. GREENWORLD executed it flawlessly.",
                author: "V. Chandrasekhar, COO"
            },
            images: ["assets/images/commercial_biophilic_office.png", "assets/images/commercial_landscape_1779252891896.png"],
            logo: null
        },
        vaastu: {
            name: "Vaastu Villa",
            subtitle: "Traditional Harmonious Gardens",
            category: "gardens",
            location: "Film Nagar, Hyderabad",
            completion: "July 2025",
            size: "15,000 Sq. Ft.",
            services: ["Vaastu Shastra Plant Curation", "Water Feature Integration", "Zen Garden Elements", "Custom Stone Work"],
            description: "Designed in strict alignment with Vaastu Shastra guidelines, this private villa garden harmonizes the natural elements of earth, water, fire, air, and space. GREENWORLD incorporated a flowing water feature in the Northeast corner, coupled with sacred and air-purifying plants such as Temple Trees (Plumeria), Jasmine, and sacred herbs. Sculpted stone steps and pathways add a sense of Zen-like structure.",
            testimonial: {
                quote: "A beautifully serene garden that brings positive energy and peace to our home. Expertly executed.",
                author: "G. V. Prasad, Resident"
            },
            images: ["assets/images/villa_landscaping_premium.png", "assets/images/garden_design_1779252909196.png"],
            logo: null
        },
        prakruthi: {
            name: "Prakruthi Farmlands",
            subtitle: "Ecological Farm Community",
            category: "farmlands",
            location: "Moinabad, Hyderabad",
            completion: "August 2025",
            size: "12 Acres",
            services: ["Master Plan Landscaping", "Fruiting Forest Curation", "Bio-retention Swales", "Natural Fencing Layouts"],
            description: "Prakruthi Farmlands is a luxury farmhouse community aiming for zero carbon impact. GREENWORLD designed and landscaped the community boundaries, native food forests, and common amenities. We used natural vegetative fencing, created bio-retention swales to filter stormwater, and curated a dense fruiting forest with Mango, Sapodilla, and Guava trees to foster a rich avian ecosystem.",
            testimonial: {
                quote: "GREENWORLD helped us manifest a genuine eco-community. The tree planting and irrigation designs are top-notch.",
                author: "S. Murthy, Community Manager"
            },
            images: ["assets/images/proj_farmhouse.png"],
            logo: null
        },
        nc: {
            name: "N&C Workspace",
            subtitle: "Urban Office Terraces",
            category: "commercial",
            location: "Begumpet, Hyderabad",
            completion: "November 2025",
            size: "9,000 Sq. Ft.",
            services: ["Terrace Gardening", "Raised Planter System", "Weatherproof Plant Curation", "Vertical Trellis Systems"],
            description: "N&C Workspace required an active rooftop terrace where employees could take calls, collaborate, and unwind. GREENWORLD developed modular raised planters containing durable, weather-resistant ornamental grasses, dwarf palms, and flowering shrubs. Vertical metal trellises with climbing Jasmine create natural partitions between meeting pods while filling the air with delicate aroma.",
            testimonial: {
                quote: "The rooftop terrace is the most popular spot in our office. The greenery is lush and very well managed.",
                author: "Sanjay Shah, Facilities Lead"
            },
            images: ["assets/images/commercial_landscape_1779252891896.png"],
            logo: null
        },
        mca: {
            name: "Measure. Control. Automate.",
            subtitle: "Smart Automated Landscaping",
            category: "commercial",
            location: "Hitech City, Hyderabad",
            completion: "December 2025",
            size: "10,500 Sq. Ft.",
            services: ["Smart Irrigation Integration", "Moisture-Sensor Networks", "Low-Water Xeric Landscaping", "Modern Hardscaping"],
            description: "For this automated technologies company, GREENWORLD engineered a high-tech xeric garden that showcases advanced automation. The garden is embedded with smart soil-moisture sensors linked to a weather-predictive drip controller. The landscape uses architectural stone aggregates, boulders, and drought-tolerant succulents, showcasing how technology can achieve stunning green aesthetics with 70% less water.",
            testimonial: {
                quote: "A perfect demonstration of modern smart landscaping. It's high-tech, stunning, and highly sustainable.",
                author: "Dr. Alok Sen, CTO"
            },
            images: ["assets/images/faq_landscape_visual.png"],
            logo: null
        },
        procural: {
            name: "Procural Aluminium Systems",
            subtitle: "Architectural Green Facades",
            category: "commercial",
            location: "Sanathnagar, Hyderabad",
            completion: "February 2026",
            size: "12,500 Sq. Ft.",
            services: ["Facade Greenery", "Architectural Planters", "Clean Air Shrubbery", "Irrigation Integration"],
            description: "Procural requested a facade-level landscaping project to soften their modern aluminium manufacturing showroom. GREENWORLD installed custom heavy-duty metallic planters integrated with their building envelope, featuring structured hedges of Ficus Benjamina and architectural palms. This clean-cut linear design complements their industrial look while creating a natural dust filter and heat barrier.",
            testimonial: {
                quote: "The green facade perfectly complements our sleek aluminium products. A great aesthetic and functional addition.",
                author: "R. Agarwal, Director"
            },
            images: ["assets/images/svc_dev_hero.png"],
            logo: null
        },
        moduli: {
            name: "Moduli Prefab Spaces",
            subtitle: "Modular Container Landscapes",
            category: "commercial",
            location: "Kondapur, Hyderabad",
            completion: "January 2026",
            size: "7,500 Sq. Ft.",
            services: ["Modular Decking Greenery", "Container Planting", "Moveable Planters", "Eco-friendly Decking"],
            description: "Moduli specializes in luxury prefab modular container spaces. The landscaping needed to be as flexible and modular as their structures. GREENWORLD created a system of moveable wooden planters, eco-friendly composite decking, and statement container trees (like Olive and Citrus) that can be easily rearranged. This layout adds warm organic contrast to the steel modules.",
            testimonial: {
                quote: "Our modular showrooms look complete and welcoming, thanks to the flexible landscape layout designed by GREENWORLD.",
                author: "P. Nair, Founder"
            },
            images: ["assets/images/service_2_1779252466400.png"],
            logo: null
        }
    };

    if (!clientKey || !clientData[clientKey]) {
        clientKey = "ananda";
    }

    const client = clientData[clientKey];

    // Update Head Title & Meta
    document.title = `${client.subtitle} | GREENWORLD Client Spaces`;
    const metaDesc = document.querySelector('meta[name="description"]');
    if (metaDesc) metaDesc.setAttribute('content', `Learn about GREENWORLD's premium landscaping work - ${client.subtitle}.`);

    // Populate Hero Section Elements
    const titleEl = document.getElementById('cd-title');
    const subtitleEl = document.getElementById('cd-subtitle');
    const bcrumbEl = document.getElementById('cd-bcrumb-name');
    const heroSec = document.querySelector('.client-details-hero');
    const logoContainer = document.getElementById('cd-hero-logo-container');
    
    if (logoContainer) {
        if (client.logo) {
            logoContainer.innerHTML = `<img src="${client.logo}" alt="Logo">`;
        } else {
            const initial = client.name ? client.name.charAt(0) : 'G';
            logoContainer.innerHTML = `<span class="csc-letter-logo">${initial}</span>`;
        }
    }
    
    if (titleEl) titleEl.textContent = client.subtitle;
    if (subtitleEl) {
        subtitleEl.textContent = client.category === 'dining' ? 'Hospitality & Dining' : client.category === 'farmlands' ? 'Farmlands & Estates' : 'Gardens & Patios';
    }
    if (bcrumbEl) bcrumbEl.textContent = client.subtitle;
    if (heroSec && client.images && client.images[0]) {
        heroSec.style.backgroundImage = `linear-gradient(rgba(13, 51, 25, 0.45), rgba(13, 51, 25, 0.7)), url('${client.images[0]}')`;
    }

    // Populate Overview
    const locEl = document.getElementById('cd-location');
    const compEl = document.getElementById('cd-completion');
    const sizeEl = document.getElementById('cd-size');
    const servEl = document.getElementById('cd-services');
    
    if (locEl) locEl.textContent = client.location;
    if (compEl) compEl.textContent = client.completion;
    if (sizeEl) sizeEl.textContent = client.size;
    if (servEl && client.services) {
        servEl.innerHTML = client.services.map(s => `<span class="service-tag">${s}</span>`).join('');
    }

    // Populate Gallery Grid
    const galleryGrid = document.getElementById('cd-gallery-grid');
    if (galleryGrid && client.images) {
        galleryGrid.innerHTML = client.images.map((img, i) => `
            <div class="gallery-item fade-up" style="--card-delay: ${i * 0.1}s" onclick="openLightbox(this)">
                <img src="${img}" alt="${client.subtitle} - Landscape View ${i + 1}" loading="lazy">
                <div class="gallery-item-overlay">
                    <svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="2">
                        <line x1="12" y1="5" x2="12" y2="19"></line>
                        <line x1="5" y1="12" x2="19" y2="12"></line>
                    </svg>
                </div>
            </div>
        `).join('');
    }

    // Populate Navigation Links
    const clientKeys = Object.keys(clientData);
    const currIndex = clientKeys.indexOf(clientKey);
    const prevIndex = (currIndex - 1 + clientKeys.length) % clientKeys.length;
    const nextIndex = (currIndex + 1) % clientKeys.length;

    const prevKey = clientKeys[prevIndex];
    const nextKey = clientKeys[nextIndex];

    const prevLink = document.getElementById('cd-prev-link');
    const nextLink = document.getElementById('cd-next-link');

    if (prevLink) {
        prevLink.href = `client-details.html?client=${prevKey}`;
        const prevNameEl = prevLink.querySelector('.nav-proj-name');
        if (prevNameEl) prevNameEl.textContent = clientData[prevKey].subtitle;
    }
    if (nextLink) {
        nextLink.href = `client-details.html?client=${nextKey}`;
        const nextNameEl = nextLink.querySelector('.nav-proj-name');
        if (nextNameEl) nextNameEl.textContent = clientData[nextKey].subtitle;
    }

    // Apply scroll reveal animations to newly loaded tags
    const newFadeUp = cdContainer.querySelectorAll('.fade-up');
    if (typeof gsap !== 'undefined' && typeof ScrollTrigger !== 'undefined') {
        newFadeUp.forEach((el) => {
            gsap.fromTo(el, 
                { opacity: 0, y: 30 },
                { 
                    opacity: 1, 
                    y: 0, 
                    duration: 0.8, 
                    ease: "power3.out",
                    scrollTrigger: {
                        trigger: el,
                        start: "top 88%",
                        toggleActions: "play none none reverse"
                    }
                }
            );
        });
    }
};

// Popstate support (back/forward buttons)
window.addEventListener('popstate', () => {
    // Re-load the page cleanly on history navigate
    window.location.reload();
});

// Orchestrates feature instantiation once loaders finish
const initAllPageFeatures = () => {
    initLenis();
    initHeaderScroll();
    initMobileMenu();
    initScrollAnimations();
    initBeforeAfterSlider();
    initPageTransitions();
    initHeroSlider();
    initClientDetails();
};

// Entrypoint trigger
if (document.readyState === 'complete' || document.readyState === 'interactive') {
    initLoader();
} else {
    window.addEventListener('load', () => {
        initLoader();
    });
}
