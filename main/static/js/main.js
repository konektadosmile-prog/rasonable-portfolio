/**
 * Eldredge Prescie Lobaton Rasonable – Portfolio Interactions
 * Vanilla JavaScript: Scroll progress, sticky header, active nav highlighting,
 * Intersection Observer reveal animations, subtle typing accent, mobile drawer,
 * project detail modal, and AJAX Django contact form handling.
 */

document.addEventListener('DOMContentLoaded', () => {
    // 1. Render Lucide Icons
    if (window.lucide) {
        window.lucide.createIcons();
    }

    const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    // 2. Sticky Header & Scroll Progress Bar
    const header = document.getElementById('siteHeader');
    const scrollProgress = document.getElementById('scrollProgress');

    const updateScrollUI = () => {
        const scrollTop = window.scrollY || document.documentElement.scrollTop;
        const docHeight = document.documentElement.scrollHeight - window.innerHeight;
        const progress = docHeight > 0 ? Math.min((scrollTop / docHeight) * 100, 100) : 0;

        if (scrollProgress) {
            scrollProgress.style.width = `${progress}%`;
        }
        if (header) {
            header.classList.toggle('is-scrolled', scrollTop > 24);
        }
    };

    window.addEventListener('scroll', updateScrollUI, { passive: true });
    updateScrollUI();

    // 3. Mobile Navigation Drawer
    const mobileToggle = document.getElementById('mobileMenuToggle');
    const mobileDrawer = document.getElementById('mobileNavDrawer');
    const mobileLinks = document.querySelectorAll('.mobile-nav-link');

    const closeMobileMenu = () => {
        if (!mobileToggle || !mobileDrawer) return;
        mobileToggle.classList.remove('is-open');
        mobileDrawer.classList.remove('is-open');
        mobileToggle.setAttribute('aria-expanded', 'false');
        mobileDrawer.setAttribute('aria-hidden', 'true');
    };

    if (mobileToggle && mobileDrawer) {
        mobileToggle.addEventListener('click', () => {
            const isOpen = mobileDrawer.classList.toggle('is-open');
            mobileToggle.classList.toggle('is-open', isOpen);
            mobileToggle.setAttribute('aria-expanded', String(isOpen));
            mobileDrawer.setAttribute('aria-hidden', String(!isOpen));
        });

        mobileLinks.forEach((link) => {
            link.addEventListener('click', closeMobileMenu);
        });

        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') closeMobileMenu();
        });
    }

    // 4. Active Navigation Link Highlighting (Intersection Observer)
    const sections = document.querySelectorAll('main section[id]');
    const navLinks = document.querySelectorAll('.nav-link, .mobile-nav-link');

    const setActiveNav = (sectionId) => {
        navLinks.forEach((link) => {
            link.classList.toggle('active', link.dataset.section === sectionId);
        });
    };

    if ('IntersectionObserver' in window && sections.length) {
        const navObserver = new IntersectionObserver(
            (entries) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        setActiveNav(entry.target.id);
                    }
                });
            },
            {
                rootMargin: '-35% 0px -55% 0px',
                threshold: 0,
            }
        );

        sections.forEach((section) => navObserver.observe(section));
    }

    // 5. Scroll-Triggered Reveal Animations (Intersection Observer)
    const revealEls = document.querySelectorAll('.reveal');

    if (prefersReducedMotion || !('IntersectionObserver' in window)) {
        revealEls.forEach((el) => el.classList.add('is-visible'));
    } else {
        const revealObserver = new IntersectionObserver(
            (entries, observer) => {
                entries.forEach((entry) => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add('is-visible');
                        observer.unobserve(entry.target);
                    }
                });
            },
            {
                threshold: 0.12,
                rootMargin: '0px 0px -40px 0px',
            }
        );

        revealEls.forEach((el) => revealObserver.observe(el));
    }

    // 6. Subtle Typing Animation for Hero Subheading
    const typingEl = document.getElementById('heroTyping');
    if (typingEl && !prefersReducedMotion) {
        const words = (typingEl.dataset.words || '')
            .split('|')
            .map((w) => w.trim())
            .filter(Boolean);

        if (words.length > 1) {
            let wordIndex = 0;
            let charIndex = words[0].length;
            let isDeleting = false;

            const tick = () => {
                const currentWord = words[wordIndex];
                if (!isDeleting) {
                    charIndex++;
                    typingEl.textContent = currentWord.slice(0, charIndex);
                    if (charIndex === currentWord.length) {
                        isDeleting = true;
                        setTimeout(tick, 2400);
                        return;
                    }
                    setTimeout(tick, 58);
                } else {
                    charIndex--;
                    typingEl.textContent = currentWord.slice(0, charIndex);
                    if (charIndex === 0) {
                        isDeleting = false;
                        wordIndex = (wordIndex + 1) % words.length;
                        setTimeout(tick, 380);
                        return;
                    }
                    setTimeout(tick, 30);
                }
            };

            setTimeout(() => {
                isDeleting = true;
                tick();
            }, 2600);
        }
    }

    // 7. Project Preview Modal
    const modal = document.getElementById('projectModal');
    const closeModalBtn = document.getElementById('closeProjectModal');
    const modalImage = document.getElementById('modalImage');
    const modalCategory = document.getElementById('modalCategory');
    const modalYear = document.getElementById('modalYear');
    const modalTitle = document.getElementById('modalTitle');
    const modalDescription = document.getElementById('modalDescription');
    const modalTools = document.getElementById('modalTools');

    const closeProjectModal = () => {
        if (!modal) return;
        modal.hidden = true;
        document.body.style.overflow = '';
    };

    document.querySelectorAll('.js-open-project-modal').forEach((btn) => {
        btn.addEventListener('click', () => {
            if (!modal) return;
            modalTitle.textContent = btn.dataset.title || '';
            modalCategory.textContent = btn.dataset.category || '';
            modalYear.textContent = btn.dataset.year || '';
            modalDescription.textContent = btn.dataset.description || '';

            if (btn.dataset.image) {
                modalImage.src = btn.dataset.image;
                modalImage.alt = `${btn.dataset.title} preview`;
                modalImage.parentElement.style.display = '';
            } else {
                modalImage.parentElement.style.display = 'none';
            }

            modalTools.innerHTML = '';
            const tools = (btn.dataset.tools || '').split(',').map((t) => t.trim()).filter(Boolean);
            tools.forEach((tool) => {
                const chip = document.createElement('span');
                chip.className = 'tool-chip';
                chip.textContent = tool;
                modalTools.appendChild(chip);
            });

            modal.hidden = false;
            document.body.style.overflow = 'hidden';
            if (closeModalBtn) closeModalBtn.focus();
        });
    });

    if (closeModalBtn) {
        closeModalBtn.addEventListener('click', closeProjectModal);
    }

    if (modal) {
        modal.addEventListener('click', (e) => {
            if (e.target === modal) closeProjectModal();
        });
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && !modal.hidden) closeProjectModal();
        });
    }

    // 8. AJAX Contact Form Submission with Django Validation
    const contactForm = document.getElementById('contactForm');
    const formFeedback = document.getElementById('formFeedback');
    const submitBtn = document.getElementById('submitContactBtn');

    if (contactForm && formFeedback && submitBtn) {
        const clearFieldErrors = () => {
            contactForm.querySelectorAll('.field-error').forEach((el) => {
                el.textContent = '';
            });
            contactForm.querySelectorAll('.form-input').forEach((input) => {
                input.classList.remove('is-invalid');
            });
        };

        const showBanner = (type, message) => {
            const iconName = type === 'success' ? 'check-circle-2' : 'alert-circle';
            formFeedback.innerHTML = `
                <div class="alert alert--${type}" role="alert">
                    <i data-lucide="${iconName}"></i>
                    <span>${message}</span>
                </div>
            `;
            formFeedback.hidden = false;
            if (window.lucide) {
                window.lucide.createIcons();
            }
        };

        contactForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            clearFieldErrors();
            formFeedback.hidden = true;

            const btnLabel = submitBtn.querySelector('.btn-label');
            const originalText = btnLabel ? btnLabel.textContent : 'Send Message';
            submitBtn.disabled = true;
            if (btnLabel) btnLabel.textContent = 'Sending...';

            try {
                const formData = new FormData(contactForm);
                const response = await fetch(contactForm.action || window.location.pathname, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest',
                    },
                });

                const data = await response.json();

                if (response.ok && data.success) {
                    showBanner('success', data.message);
                    contactForm.reset();
                } else {
                    showBanner('error', data.message || 'Please check the form fields and try again.');
                    if (data.errors) {
                        Object.entries(data.errors).forEach(([field, messages]) => {
                            const errEl = contactForm.querySelector(`[data-error-for="${field}"]`);
                            const inputEl = contactForm.querySelector(`[name="${field}"]`);
                            if (errEl && messages.length) {
                                errEl.textContent = messages[0];
                            }
                            if (inputEl) {
                                inputEl.classList.add('is-invalid');
                            }
                        });
                    }
                }
            } catch (err) {
                showBanner('error', 'Something went wrong while sending your message. Please try again.');
            } finally {
                submitBtn.disabled = false;
                if (btnLabel) btnLabel.textContent = originalText;
            }
        });
    }
});
