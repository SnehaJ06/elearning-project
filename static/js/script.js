document.addEventListener('DOMContentLoaded', function() {
    // Initialize Bootstrap tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    const tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize Bootstrap popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    const popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Handle assignment search filtering
    const assignmentSearch = document.getElementById('assignment-search');
    if (assignmentSearch) {
        assignmentSearch.addEventListener('input', function() {
            const searchText = this.value.toLowerCase();
            const assignmentItems = document.querySelectorAll('.assignment-item');
            
            assignmentItems.forEach(item => {
                const title = item.querySelector('.assignment-title').textContent.toLowerCase();
                const description = item.querySelector('.assignment-description').textContent.toLowerCase();
                
                if (title.includes(searchText) || description.includes(searchText)) {
                    item.style.display = 'block';
                } else {
                    item.style.display = 'none';
                }
            });
        });
    }

    // Handle course search filtering
    const courseSearch = document.getElementById('course-search');
    if (courseSearch) {
        courseSearch.addEventListener('input', function() {
            const searchText = this.value.toLowerCase();
            const courseItems = document.querySelectorAll('.course-card');
            
            courseItems.forEach(item => {
                const title = item.querySelector('.card-title').textContent.toLowerCase();
                const description = item.querySelector('.card-text').textContent.toLowerCase();
                
                if (title.includes(searchText) || description.includes(searchText)) {
                    item.closest('.col').style.display = 'block';
                } else {
                    item.closest('.col').style.display = 'none';
                }
            });
        });
    }

    // Course progress animation
    const progressBars = document.querySelectorAll('.progress-bar');
    progressBars.forEach(bar => {
        const percentage = bar.getAttribute('aria-valuenow');
        bar.style.width = '0%';
        
        setTimeout(() => {
            bar.style.transition = 'width 1s ease-in-out';
            bar.style.width = percentage + '%';
        }, 200);
    });

    // Form validation
    const forms = document.querySelectorAll('.needs-validation');
    
    Array.from(forms).forEach(form => {
        form.addEventListener('submit', event => {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            
            form.classList.add('was-validated');
        }, false);
    });

    // Module completion toggle
    const moduleCompleteBtns = document.querySelectorAll('.module-complete-btn');
    moduleCompleteBtns.forEach(btn => {
        btn.addEventListener('click', async function() {
            const moduleId = this.getAttribute('data-module-id');
            const form = document.getElementById(`complete-module-${moduleId}`);
            form.submit();
        });
    });

    // Rich text editor initialization for assignment descriptions and submissions
    const richTextAreas = document.querySelectorAll('.rich-text-editor');
    richTextAreas.forEach(textarea => {
        if (textarea) {
            // This is a simple enhancement - in a real app we'd use a proper rich text editor library
            textarea.addEventListener('keydown', function(e) {
                // Allow tab key for indentation
                if (e.key === 'Tab') {
                    e.preventDefault();
                    
                    // Insert tab at cursor position
                    const start = this.selectionStart;
                    const end = this.selectionEnd;
                    
                    this.value = this.value.substring(0, start) + "    " + this.value.substring(end);
                    
                    // Move cursor after the inserted tab
                    this.selectionStart = this.selectionEnd = start + 4;
                }
            });
        }
    });

    // Dashboard analytics charts - placeholder
    const dashboardChart = document.getElementById('dashboard-chart');
    if (dashboardChart) {
        // If we had Chart.js available, we would initialize it here
        console.log('Dashboard chart would be initialized here');
    }

    // Course enrollment confirmation
    const enrollBtns = document.querySelectorAll('.enroll-btn');
    enrollBtns.forEach(btn => {
        btn.addEventListener('click', function(e) {
            if (!confirm('Are you sure you want to enroll in this course?')) {
                e.preventDefault();
            }
        });
    });

    // Due date highlight for assignments
    const dueDates = document.querySelectorAll('.due-date');
    dueDates.forEach(dateElement => {
        const dueDate = new Date(dateElement.getAttribute('data-date'));
        const now = new Date();
        const daysRemaining = Math.floor((dueDate - now) / (1000 * 60 * 60 * 24));
        
        if (daysRemaining < 0) {
            dateElement.classList.add('text-danger');
            dateElement.innerHTML += ' <span class="badge bg-danger">Overdue</span>';
        } else if (daysRemaining < 3) {
            dateElement.classList.add('text-warning');
            dateElement.innerHTML += ` <span class="badge bg-warning text-dark">${daysRemaining} days left</span>`;
        }
    });

    // Smooth scrolling for page anchors
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            
            const targetId = this.getAttribute('href');
            if (targetId !== '#') {
                document.querySelector(targetId).scrollIntoView({
                    behavior: 'smooth'
                });
            }
        });
    });
});
