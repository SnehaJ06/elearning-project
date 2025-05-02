document.addEventListener('DOMContentLoaded', function() {
    // Initialize AOS (Animate On Scroll)
    if (typeof AOS !== 'undefined') {
        AOS.init({
            duration: 800,
            easing: 'ease-in-out',
            once: true,
            mirror: false
        });
    }

    // Custom animation for hero section
    const heroTitle = document.querySelector('.hero h1');
    const heroText = document.querySelector('.hero p');
    const heroBtn = document.querySelector('.hero .btn');

    if (heroTitle && heroText && heroBtn) {
        setTimeout(() => {
            heroTitle.style.opacity = '0';
            heroTitle.style.transform = 'translateY(20px)';
            heroTitle.style.transition = 'opacity 0.8s ease-in-out, transform 0.8s ease-in-out';
            
            setTimeout(() => {
                heroTitle.style.opacity = '1';
                heroTitle.style.transform = 'translateY(0)';
                
                setTimeout(() => {
                    heroText.style.opacity = '0';
                    heroText.style.transform = 'translateY(20px)';
                    heroText.style.transition = 'opacity 0.8s ease-in-out, transform 0.8s ease-in-out';
                    
                    setTimeout(() => {
                        heroText.style.opacity = '1';
                        heroText.style.transform = 'translateY(0)';
                        
                        setTimeout(() => {
                            heroBtn.style.opacity = '0';
                            heroBtn.style.transform = 'translateY(20px)';
                            heroBtn.style.transition = 'opacity 0.8s ease-in-out, transform 0.8s ease-in-out';
                            
                            setTimeout(() => {
                                heroBtn.style.opacity = '1';
                                heroBtn.style.transform = 'translateY(0)';
                            }, 100);
                        }, 200);
                    }, 100);
                }, 200);
            }, 100);
        }, 200);
    }

    // Course card animations on hover
    const courseCards = document.querySelectorAll('.course-card');
    courseCards.forEach(card => {
        card.addEventListener('mouseenter', function() {
            this.style.transition = 'transform 0.3s ease, box-shadow 0.3s ease';
            this.style.transform = 'translateY(-10px)';
            this.style.boxShadow = '0 15px 30px rgba(0, 0, 0, 0.1)';
        });
        
        card.addEventListener('mouseleave', function() {
            this.style.transform = 'translateY(0)';
            this.style.boxShadow = '0 5px 15px rgba(0, 0, 0, 0.1)';
        });
    });

    // Dashboard stats counter animation
    const statsCounters = document.querySelectorAll('.dashboard-stats');
    statsCounters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-target'), 10);
        const duration = 1500; // milliseconds
        const step = 30; // update interval
        const increment = target / (duration / step);
        let current = 0;
        
        const updateCounter = () => {
            current += increment;
            if (current > target) {
                current = target;
                clearInterval(counterInterval);
            }
            counter.textContent = Math.floor(current);
        };
        
        const counterInterval = setInterval(updateCounter, step);
    });

    // Animate progress circles
    const progressCircles = document.querySelectorAll('.progress-circle');
    progressCircles.forEach(circle => {
        const percent = circle.getAttribute('data-percent');
        const radius = circle.getAttribute('r');
        const circumference = 2 * Math.PI * radius;
        
        circle.style.strokeDasharray = circumference;
        circle.style.strokeDashoffset = circumference;
        
        setTimeout(() => {
            circle.style.transition = 'stroke-dashoffset 2s ease-in-out';
            circle.style.strokeDashoffset = circumference - (percent / 100) * circumference;
        }, 300);
    });

    // Module completion animation
    const completeButtons = document.querySelectorAll('.module-complete-btn');
    completeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const moduleItem = this.closest('.module-item');
            moduleItem.classList.add('module-completed-animation');
            moduleItem.style.transition = 'background-color 0.5s ease';
            moduleItem.style.backgroundColor = 'rgba(67, 160, 71, 0.1)';
        });
    });

    // Button click effect
    const buttons = document.querySelectorAll('.btn');
    buttons.forEach(button => {
        button.addEventListener('click', function(e) {
            // Create ripple effect
            const circle = document.createElement('div');
            const diameter = Math.max(this.clientWidth, this.clientHeight);
            
            circle.style.width = circle.style.height = `${diameter}px`;
            circle.style.left = `${e.clientX - this.offsetLeft - diameter / 2}px`;
            circle.style.top = `${e.clientY - this.offsetTop - diameter / 2}px`;
            circle.classList.add('ripple');
            
            // Remove existing ripples
            const ripple = this.querySelector('.ripple');
            if (ripple) {
                ripple.remove();
            }
            
            this.appendChild(circle);
            
            // Clean up the ripple after animation
            setTimeout(() => {
                if (circle) {
                    circle.remove();
                }
            }, 600);
        });
    });

    // Create staggered entrance for lists
    const animatedLists = document.querySelectorAll('.animated-list');
    animatedLists.forEach(list => {
        const items = list.querySelectorAll('li, .list-item, .col, .card');
        items.forEach((item, index) => {
            item.style.opacity = '0';
            item.style.transform = 'translateY(20px)';
            item.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
            
            setTimeout(() => {
                item.style.opacity = '1';
                item.style.transform = 'translateY(0)';
            }, 100 * (index + 1));
        });
    });
    
    // YouTube video container enhancements
    const videoContainers = document.querySelectorAll('.video-container');
    videoContainers.forEach(container => {
        // Add a overlay before video loads
        const overlay = document.createElement('div');
        overlay.classList.add('video-overlay');
        overlay.style.position = 'absolute';
        overlay.style.top = '0';
        overlay.style.left = '0';
        overlay.style.width = '100%';
        overlay.style.height = '100%';
        overlay.style.backgroundColor = 'rgba(0, 0, 0, 0.2)';
        overlay.style.display = 'flex';
        overlay.style.alignItems = 'center';
        overlay.style.justifyContent = 'center';
        overlay.style.zIndex = '1';
        overlay.style.transition = 'opacity 0.3s ease';
        
        const playIcon = document.createElement('div');
        playIcon.innerHTML = '<i class="fas fa-play-circle fa-4x" style="color: white; opacity: 0.8;"></i>';
        overlay.appendChild(playIcon);
        
        // Add hover effect
        container.addEventListener('mouseenter', () => {
            overlay.style.backgroundColor = 'rgba(0, 0, 0, 0.4)';
            playIcon.style.transform = 'scale(1.1)';
            playIcon.style.transition = 'transform 0.3s ease';
        });
        
        container.addEventListener('mouseleave', () => {
            overlay.style.backgroundColor = 'rgba(0, 0, 0, 0.2)';
            playIcon.style.transform = 'scale(1)';
        });
        
        // Handle iframe loading
        const iframe = container.querySelector('iframe');
        if (iframe) {
            // When iframe loads, remove overlay
            iframe.addEventListener('load', () => {
                overlay.style.opacity = '0';
                setTimeout(() => {
                    overlay.remove();
                }, 300);
            });
            
            // Add overlay before iframe loads
            container.insertBefore(overlay, iframe);
        }
    });

    // Add animation to notifications
    const notifications = document.querySelectorAll('.notification');
    notifications.forEach(notification => {
        notification.style.opacity = '0';
        notification.style.transform = 'translateX(20px)';
        notification.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
        
        setTimeout(() => {
            notification.style.opacity = '1';
            notification.style.transform = 'translateX(0)';
            
            // Auto-hide after a delay
            if (notification.classList.contains('auto-hide')) {
                setTimeout(() => {
                    notification.style.opacity = '0';
                    notification.style.transform = 'translateX(20px)';
                    
                    setTimeout(() => {
                        notification.remove();
                    }, 500);
                }, 5000);
            }
        }, 300);
    });
});
