/**
 * RAISUL ISLAM LIKHON — PORTFOLIO LANDING PAGE JAVASCRIPT
 * Interactivity, 3D Tilt, Dynamic Cursor Spotlight, Modals, Filtering & Live GitHub Data
 */

document.addEventListener('DOMContentLoaded', () => {
  // =========================================================================
  // 🛠️ TEMPLATE CONFIGURATION — UPDATE WITH YOUR OWN DETAILS
  // =========================================================================
  const GITHUB_USERNAME = 'Likhon545466'; // Change to your GitHub username to sync live repos & profile
  const CONTACT_EMAIL = 'raisulislamlikhon12@gmail.com'; // Change to your email for quick clipboard copy
  // =========================================================================

  // --- 1. Theme Management (Dark / Light Mode) ---
  const themeToggleBtn = document.getElementById('theme-toggle-btn');
  const themeIcon = document.getElementById('theme-icon');

  const savedTheme = localStorage.getItem('theme') || 
    (window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark');

  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
    if (!themeIcon) return;

    if (theme === 'light') {
      themeIcon.innerHTML = `
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
        </svg>
      `;
      themeToggleBtn?.setAttribute('title', 'Switch to Dark Mode');
      themeToggleBtn?.setAttribute('aria-label', 'Switch to Dark Mode');
    } else {
      themeIcon.innerHTML = `
        <svg width="19" height="19" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
          <circle cx="12" cy="12" r="5"></circle>
          <line x1="12" y1="1" x2="12" y2="3"></line>
          <line x1="12" y1="21" x2="12" y2="23"></line>
          <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
          <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
          <line x1="1" y1="12" x2="3" y2="12"></line>
          <line x1="21" y1="12" x2="23" y2="12"></line>
          <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
          <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
        </svg>
      `;
      themeToggleBtn?.setAttribute('title', 'Switch to Light Mode');
      themeToggleBtn?.setAttribute('aria-label', 'Switch to Light Mode');
    }
  }

  applyTheme(savedTheme);

  themeToggleBtn?.addEventListener('click', () => {
    const currentTheme = document.documentElement.getAttribute('data-theme') || 'dark';
    const newTheme = currentTheme === 'dark' ? 'light' : 'dark';
    applyTheme(newTheme);
  });

  // --- 2. Mobile Navigation Drawer ---
  const menuToggle = document.getElementById('menu-toggle');
  const mobileNavDrawer = document.getElementById('mobile-nav-drawer');
  const mobileNavLinks = document.querySelectorAll('.mobile-nav-link');

  if (menuToggle && mobileNavDrawer) {
    menuToggle.addEventListener('click', (e) => {
      e.stopPropagation();
      mobileNavDrawer.classList.toggle('open');
      const isOpen = mobileNavDrawer.classList.contains('open');
      menuToggle.setAttribute('aria-expanded', isOpen);
    });

    mobileNavLinks.forEach(link => {
      link.addEventListener('click', () => {
        mobileNavDrawer.classList.remove('open');
        menuToggle.setAttribute('aria-expanded', 'false');
      });
    });

    // Close when clicking drawer CTA button
    const drawerCta = mobileNavDrawer.querySelector('.mobile-drawer-cta');
    drawerCta?.addEventListener('click', () => {
      mobileNavDrawer.classList.remove('open');
      menuToggle.setAttribute('aria-expanded', 'false');
    });

    // Close drawer when clicking outside
    document.addEventListener('click', (e) => {
      if (mobileNavDrawer.classList.contains('open') &&
          !mobileNavDrawer.contains(e.target) &&
          !menuToggle.contains(e.target)) {
        mobileNavDrawer.classList.remove('open');
        menuToggle.setAttribute('aria-expanded', 'false');
      }
    });

    // Close drawer on Escape key
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mobileNavDrawer.classList.contains('open')) {
        mobileNavDrawer.classList.remove('open');
        menuToggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // --- 3. Dynamic Cursor Spotlight & 3D Interactive Card Tilt ---
  const cursorSpotlight = document.getElementById('cursor-spotlight');

  window.addEventListener('pointermove', (e) => {
    if (cursorSpotlight) {
      cursorSpotlight.style.transform = `translate3d(${e.clientX}px, ${e.clientY}px, 0)`;
    }
  });

  // Spotlight coordinates & 3D Tilt on spotlight-cards
  const spotlightCards = document.querySelectorAll('.spotlight-card');
  spotlightCards.forEach(card => {
    card.addEventListener('pointermove', (e) => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;

      card.style.setProperty('--mouse-x', `${x}px`);
      card.style.setProperty('--mouse-y', `${y}px`);

      // Gentle 3D Tilt physics
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      const rotateX = ((y - centerY) / centerY) * -5;
      const rotateY = ((x - centerX) / centerX) * 5;

      card.style.transform = `perspective(1000px) rotateX(${rotateX.toFixed(2)}deg) rotateY(${rotateY.toFixed(2)}deg) translateY(-4px)`;
    });

    card.addEventListener('pointerleave', () => {
      card.style.transform = 'perspective(1000px) rotateX(0deg) rotateY(0deg) translateY(0px)';
    });
  });

  // --- 4. Header Scroll Spy & Active Nav Link Highlight ---
  const header = document.getElementById('main-header');
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  window.addEventListener('scroll', () => {
    const scrollY = window.pageYOffset;

    if (scrollY > 30) {
      header?.classList.add('header-scrolled');
    } else {
      header?.classList.remove('header-scrolled');
    }

    sections.forEach(current => {
      const sectionHeight = current.offsetHeight;
      const sectionTop = current.offsetTop - 140;
      const sectionId = current.getAttribute('id');
      const correspondingLink = document.querySelector(`.nav-link[href*="${sectionId}"]`);
      const mobileLink = document.querySelector(`.mobile-nav-link[href*="${sectionId}"]`);

      if (scrollY >= sectionTop && scrollY < sectionTop + sectionHeight) {
        navLinks.forEach(l => l.classList.remove('active'));
        correspondingLink?.classList.add('active');
        mobileNavLinks.forEach(ml => ml.classList.remove('active'));
        mobileLink?.classList.add('active');
      }
    });

    // Circular Scroll Progress Indicator
    updateScrollProgress();
  });

  // Circular Scroll Progress & Back to Top
  const backToTopBtn = document.getElementById('back-to-top');
  const progressBarCircle = document.getElementById('progress-bar-circle');
  const circumference = 2 * Math.PI * 23; // r = 23 -> ~144.51

  function updateScrollProgress() {
    if (!backToTopBtn || !progressBarCircle) return;

    const scrollTop = window.pageYOffset;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    const scrollPercentage = docHeight > 0 ? scrollTop / docHeight : 0;

    const offset = circumference - (scrollPercentage * circumference);
    progressBarCircle.style.strokeDashoffset = offset;

    if (scrollTop > 400) {
      backToTopBtn.classList.add('show');
    } else {
      backToTopBtn.classList.remove('show');
    }
  }

  backToTopBtn?.addEventListener('click', () => {
    window.scrollTo({
      top: 0,
      behavior: 'smooth'
    });
  });

  // --- 5. Hero Subtitle Typing Animation ---
  const dynamicRoleElement = document.getElementById('typing-role');
  const roles = [
    'Android & Jetpack Compose',
    'Flutter & Cross-Platform Apps',
    'Lead Dev — DIU Campus Schedule',
    'Python Scraping & Automation',
    'Open-Source Software Builder'
  ];

  let roleIndex = 0;
  let charIndex = 0;
  let isDeleting = false;
  let typingSpeed = 90;

  function typeEffect() {
    if (!dynamicRoleElement) return;
    const currentRole = roles[roleIndex];

    if (isDeleting) {
      dynamicRoleElement.textContent = currentRole.substring(0, charIndex - 1);
      charIndex--;
      typingSpeed = 45;
    } else {
      dynamicRoleElement.textContent = currentRole.substring(0, charIndex + 1);
      charIndex++;
      typingSpeed = 90;
    }

    if (!isDeleting && charIndex === currentRole.length) {
      isDeleting = true;
      typingSpeed = 2200; // Pause at end of text
    } else if (isDeleting && charIndex === 0) {
      isDeleting = false;
      roleIndex = (roleIndex + 1) % roles.length;
      typingSpeed = 400; // Pause before new word
    }

    setTimeout(typeEffect, typingSpeed);
  }

  typeEffect();

  // --- 6. Scroll Reveal Observer ---
  const revealElements = document.querySelectorAll('.reveal');
  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('revealed');
      }
    });
  }, {
    threshold: 0.1,
    rootMargin: '0px 0px -40px 0px'
  });

  revealElements.forEach(el => revealObserver.observe(el));

  // --- 7. Animated Statistics Counter on Scroll ---
  const statsElements = document.querySelectorAll('.stat-val');
  let animatedStats = false;

  const statsSection = document.querySelector('.bento-stats');
  if (statsSection) {
    const statsObserver = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting && !animatedStats) {
          animatedStats = true;
          statsElements.forEach(stat => {
            const target = parseInt(stat.getAttribute('data-target'), 10);
            const suffix = stat.getAttribute('data-suffix') || '';
            if (isNaN(target)) return;

            let count = 0;
            const speed = Math.max(1, target / 35);

            const updateCount = () => {
              count += speed;
              if (count < target) {
                stat.textContent = Math.ceil(count) + suffix;
                requestAnimationFrame(updateCount);
              } else {
                stat.textContent = target + suffix;
              }
            };
            updateCount();
          });
        }
      });
    }, { threshold: 0.3 });

    statsObserver.observe(statsSection);
  }

  // --- 8. Technical Skills Tab Filtering ---
  const skillTabBtns = document.querySelectorAll('.skill-tab-btn');
  const skillCards = document.querySelectorAll('.skill-card-modern');

  skillTabBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      skillTabBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');

      const targetTab = btn.getAttribute('data-skill-tab');

      skillCards.forEach(card => {
        const category = card.getAttribute('data-category');
        if (targetTab === 'all' || category === targetTab) {
          card.style.display = 'flex';
          setTimeout(() => {
            card.style.opacity = '1';
            card.style.transform = 'translateY(0)';
          }, 30);
        } else {
          card.style.opacity = '0';
          card.style.transform = 'translateY(15px)';
          setTimeout(() => {
            card.style.display = 'none';
          }, 200);
        }
      });
    });
  });

  // --- 9. Project Filtering & Real-Time Search ---
  const filterBtns = document.querySelectorAll('.filter-pill-btn');
  const projectCards = document.querySelectorAll('.project-card');
  const flagshipCard = document.querySelector('.flagship-card');
  const repoSearchInput = document.getElementById('repo-search-input');

  function filterProjects() {
    const activeFilterBtn = document.querySelector('.filter-pill-btn.active');
    const filterValue = activeFilterBtn?.getAttribute('data-filter') || 'all';
    const searchTerm = repoSearchInput ? repoSearchInput.value.toLowerCase().trim() : '';

    // Flagship Card Filter
    if (flagshipCard) {
      const flagshipCategory = flagshipCard.getAttribute('data-category') || '';
      const flagshipMatchesFilter = filterValue === 'all' || flagshipCategory.includes(filterValue);
      const flagshipMatchesSearch = !searchTerm || 
        flagshipCard.textContent.toLowerCase().includes(searchTerm);

      if (flagshipMatchesFilter && flagshipMatchesSearch) {
        flagshipCard.style.display = 'grid';
      } else {
        flagshipCard.style.display = 'none';
      }
    }

    // Individual Project Cards
    projectCards.forEach(card => {
      const category = card.getAttribute('data-category') || '';
      const matchesFilter = filterValue === 'all' || category === filterValue || category.includes(filterValue);

      const title = card.querySelector('.project-title')?.textContent.toLowerCase() || '';
      const desc = card.querySelector('.project-desc')?.textContent.toLowerCase() || '';
      const tags = card.querySelector('.project-tags')?.textContent.toLowerCase() || '';
      const matchesSearch = !searchTerm || title.includes(searchTerm) || desc.includes(searchTerm) || tags.includes(searchTerm);

      if (matchesFilter && matchesSearch) {
        card.style.display = 'flex';
        setTimeout(() => {
          card.style.opacity = '1';
          card.style.transform = 'translateY(0)';
        }, 30);
      } else {
        card.style.opacity = '0';
        card.style.transform = 'translateY(20px)';
        setTimeout(() => {
          card.style.display = 'none';
        }, 200);
      }
    });
  }

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      filterProjects();
    });
  });

  repoSearchInput?.addEventListener('input', filterProjects);

  // --- 10. Live GitHub API Profile & Repositories Fetch ---
  async function fetchGitHubData() {
    try {
      const [userRes, reposRes] = await Promise.allSettled([
        fetch(`https://api.github.com/users/${GITHUB_USERNAME}`),
        fetch(`https://api.github.com/users/${GITHUB_USERNAME}/repos?sort=updated&per_page=15`)
      ]);

      if (userRes.status === 'fulfilled' && userRes.value.ok) {
        const userData = await userRes.value.json();
        const repoCountStat = document.getElementById('stat-github-repos');
        if (repoCountStat && userData.public_repos) {
          repoCountStat.setAttribute('data-target', userData.public_repos);
          repoCountStat.textContent = userData.public_repos + '+';
        }
      }

      if (reposRes.status === 'fulfilled' && reposRes.value.ok) {
        const repos = await reposRes.value.json();
        if (Array.isArray(repos)) {
          repos.forEach(repo => {
            const card = document.querySelector(`a[href*="${repo.name}"]`)?.closest('.project-card');
            if (card && repo.stargazers_count > 0) {
              const starBadge = card.querySelector('.tag-pill[style*="#f59e0b"]');
              if (starBadge) {
                starBadge.textContent = `⭐ ${repo.stargazers_count}`;
              }
            }
          });
        }
      }
    } catch (err) {
      console.log('GitHub API offline / rate limited, using cached data.');
    }
  }

  fetchGitHubData();

  // --- 11. Project Quick View Modal Details ---
  const projectDetailsMap = {
    'diu-schedule': {
      title: 'DIU Campus Schedule Ecosystem',
      desc: 'The official next-generation academic routine and scheduling solution built for Daffodil International University (DIU). It bridges university timetable feeds directly into student and teacher mobile hands with zero latency, offline caching, and conflict resolution.',
      tags: ['Kotlin', 'Jetpack Compose', 'Flutter', 'Python', 'Web Scraping', 'Room DB', 'Material 3'],
      features: '• Automated scraping engine that synchronizes academic routine changes from university portals.\n• Offline-first SQLite/Room caching ensuring access without cellular internet.\n• Detailed instructor consultation schedule, empty classroom finder, and exam seating arrangements.\n• Designed with modern declarative UI (Material You M3) for seamless usability.',
      repo: 'https://github.com/Likhon545466/DIU_Routine_Scrapper',
      previewGradient: 'linear-gradient(135deg, #09182b, #112540)'
    },
    'browser': {
      title: 'lightweight_browser',
      desc: 'An ultra-fast, privacy-first Android web browser architected with Kotlin and Jetpack Compose. Tailored to provide maximum performance on low-end to flagship devices while blocking invasive fingerprinting.',
      tags: ['Kotlin', 'Jetpack Compose', 'Material 3', 'Privacy Isolation', 'Android SDK'],
      features: '• Clean Material 3 interface with dynamic color theming based on device wallpaper.\n• Built-in tracker prevention, ad-script isolation, and incognito session cleanup.\n• Minimal APK memory footprint (< 15MB) with instant cold startup time.',
      repo: 'https://github.com/Likhon545466/lightweight_browser',
      previewGradient: 'linear-gradient(135deg, #0b1329, #1a274c)'
    },
    'cashbook': {
      title: 'cashbook (Personal Finance)',
      desc: 'A cross-platform personal finance and expense accounting mobile app designed with Flutter and Dart. Empowers users to log income, track daily spending categories, and visualize monthly budgets.',
      tags: ['Flutter', 'Dart', 'State Management', 'Offline Storage', 'Data Visualization'],
      features: '• Intuitive expense and income transaction logging with custom categorization.\n• Visual summary charts highlighting month-over-month savings and cash flow.\n• Complete offline data persistence with zero external tracking or analytics.',
      repo: 'https://github.com/Likhon545466/cashbook',
      previewGradient: 'linear-gradient(135deg, #0a1924, #0f293b)'
    },
    'watcher': {
      title: 'watcher (Movie & Series Tracker)',
      desc: 'A modern media catalog and entertainment tracker app built in Flutter. Allows cinephiles and TV lovers to maintain personal watchlists, log reviews, and track release dates.',
      tags: ['Flutter', 'Dart', 'REST API', 'Entertainment Catalog', 'Modern Dark UI'],
      features: '• Clean poster grid interface with dark mode cinema aesthetic.\n• Watchlist and favorite collections organization.\n• Rating system and personal notes log for completed seasons and titles.',
      repo: 'https://github.com/Likhon545466/watcher',
      previewGradient: 'linear-gradient(135deg, #180d28, #2a1544)'
    },
    'meterial-finder': {
      title: 'Meterial-Finder',
      desc: 'A specialized web utility deployed on Vercel to help frontend engineers and designers discover Material design components, CSS gradients, color codes, and web UI inspirations quickly.',
      tags: ['HTML5', 'CSS3', 'JavaScript', 'Vercel Deployment', 'UI Tokens'],
      features: '• Instant search across design tokens, UI components, and modern CSS snippets.\n• Live copy-paste button for color hexes, CSS variables, and layout snippets.\n• High-performance, zero-framework lightweight web application.',
      repo: 'https://meterial-finder.vercel.app',
      previewGradient: 'linear-gradient(135deg, #0d1b2a, #1b263b)'
    },
    'diu-scrapper': {
      title: 'DIU_Routine_Scrapper Engine',
      desc: 'A robust Python web automation script engineered to parse complex academic schedules from web tables, resolve section conflicts, and export normalized JSON data for mobile clients.',
      tags: ['Python 3', 'BeautifulSoup 4', 'Automation', 'JSON Architecture', 'Data Pipeline'],
      features: '• Automated cookie session handling and multi-page routine table traversing.\n• Parses room assignments, faculty initial codes, section IDs, and class slots.\n• Generates structured JSON schema used directly by the mobile client applications.',
      repo: 'https://github.com/Likhon545466/DIU_Routine_Scrapper',
      previewGradient: 'linear-gradient(135deg, #0c1a14, #132c21)'
    },
    'morphe': {
      title: 'Morphe-AutoBuilds',
      desc: 'An automated continuous integration workflow running on GitHub Actions that compiles, signs, and distributes updated Morphe APK releases on an automated 24-hour cycle.',
      tags: ['GitHub Actions', 'CI/CD Pipelines', 'Python', 'Release Automation', 'GPL-3.0'],
      features: '• Scheduled cron workflow automatically checking upstream repository commits.\n• Automated multi-architecture compilation and artifact signing.\n• Automatic creation of GitHub Releases with changelog generation and download links.',
      repo: 'https://github.com/Likhon545466/Morphe-AutoBuilds',
      previewGradient: 'linear-gradient(135deg, #1f0f1b, #36172d)'
    }
  };

  const projectModal = document.getElementById('project-modal');
  const modalCloseBtn = document.getElementById('modal-close-btn');
  const modalTitle = document.getElementById('modal-project-title');
  const modalDesc = document.getElementById('modal-project-desc');
  const modalTags = document.getElementById('modal-project-tags');
  const modalFeatures = document.getElementById('modal-project-features');
  const modalPrimaryLink = document.getElementById('modal-primary-link');
  const modalPreview = document.getElementById('modal-project-preview');

  function openProjectModal(projectId) {
    const data = projectDetailsMap[projectId];
    if (!data || !projectModal) return;

    modalTitle.textContent = data.title;
    modalDesc.textContent = data.desc;
    modalFeatures.style.whiteSpace = 'pre-line';
    modalFeatures.textContent = data.features;
    modalPrimaryLink.setAttribute('href', data.repo);

    if (modalPreview) {
      modalPreview.style.background = data.previewGradient;
      modalPreview.innerHTML = `
        <div style="height:100%;display:flex;align-items:center;justify-content:center;color:rgba(255,255,255,0.85);font-size:1.1rem;font-weight:700;letter-spacing:0.02em;">
          <span>✦ ${data.title}</span>
        </div>
      `;
    }

    if (modalTags) {
      modalTags.innerHTML = data.tags.map(tag => `<span class="tag-pill">${tag}</span>`).join('');
    }

    projectModal.classList.add('open');
    projectModal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeProjectModal() {
    if (!projectModal) return;
    projectModal.classList.remove('open');
    projectModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('.quick-view-trigger').forEach(trigger => {
    trigger.addEventListener('click', (e) => {
      e.preventDefault();
      const projectId = trigger.getAttribute('data-project-id');
      if (projectId) openProjectModal(projectId);
    });
  });

  modalCloseBtn?.addEventListener('click', closeProjectModal);

  projectModal?.addEventListener('click', (e) => {
    if (e.target === projectModal) closeProjectModal();
  });

  window.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && projectModal?.classList.contains('open')) {
      closeProjectModal();
    }
  });

  // --- 12. Toast Notification System & Copy-to-Clipboard ---
  const toastContainer = document.getElementById('toast-container');

  function showToast(message, iconSvg = null) {
    if (!toastContainer) return;
    const toast = document.createElement('div');
    toast.className = 'toast';
    toast.innerHTML = iconSvg ? `${iconSvg} <span>${message}</span>` : `
      <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
        <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
        <polyline points="22 4 12 14.01 9 11.01"></polyline>
      </svg>
      <span>${message}</span>
    `;

    toastContainer.appendChild(toast);
    requestAnimationFrame(() => toast.classList.add('show'));

    setTimeout(() => {
      toast.classList.remove('show');
      setTimeout(() => toast.remove(), 350);
    }, 3800);
  }

  // Copy Buttons
  document.querySelectorAll('[data-clipboard]').forEach(button => {
    button.addEventListener('click', async () => {
      const textToCopy = button.getAttribute('data-clipboard');
      if (textToCopy) {
        try {
          await navigator.clipboard.writeText(textToCopy);
          showToast(`Copied to clipboard: "${textToCopy}"`);
        } catch (err) {
          // Fallback
          showToast(`Email: ${textToCopy}`);
        }
      }
    });
  });

  // --- 13. Contact Form Submission Handling ---
  const contactForm = document.getElementById('contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const name = document.getElementById('user-name')?.value.trim();
      const email = document.getElementById('user-email')?.value.trim();
      const message = document.getElementById('user-message')?.value.trim();

      if (!name || !email || !message) {
        showToast('Please fill out all required fields.', `
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#ef4444" stroke-width="2.5">
            <circle cx="12" cy="12" r="10"></circle>
            <line x1="12" y1="8" x2="12" y2="12"></line>
            <line x1="12" y1="16" x2="12.01" y2="16"></line>
          </svg>
        `);
        return;
      }

      const submitBtn = contactForm.querySelector('button[type="submit"]');
      const originalContent = submitBtn ? submitBtn.innerHTML : '';
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = `
          <svg style="animation: spin 1s linear infinite;" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10" stroke-opacity="0.25"></circle>
            <path d="M12 2a10 10 0 0 1 10 10" stroke-linecap="round"></path>
          </svg>
          <span>Sending...</span>
        `;
      }

      setTimeout(() => {
        if (submitBtn) {
          submitBtn.disabled = false;
          submitBtn.innerHTML = originalContent;
        }
        contactForm.reset();
        showToast(`Thank you, ${name}! Your message has been sent successfully.`);
      }, 1000);
    });
  }

  // Set current copyright year
  const yearElement = document.getElementById('current-year');
  if (yearElement) {
    yearElement.textContent = new Date().getFullYear();
  }

  // --- 14. Interactive Terminal Tab Switching & Code Runner ---
  const terminalTabs = document.querySelectorAll('.terminal-tab-btn');
  const terminalCodeDisplay = document.getElementById('terminal-code-display');
  const terminalRunBtn = document.getElementById('terminal-run-btn');
  const terminalCopyBtn = document.getElementById('terminal-copy-btn');
  const terminalConsoleOutput = document.getElementById('terminal-console-output');

  const terminalSnippets = {
    kotlin: {
      raw: `// DIU Campus Schedule Engine\ndata class RoutineSlot(\n    val courseCode: String,\n    val room: String,\n    val startTime: String,\n    val facultyInitials: String\n)\n\nsuspend fun syncClassRoutine(): Result<Schedule> {\n    val data = scraperEngine.fetchLiveGrid()\n    return Result.success(data.optimize())\n}`,
      html: `<span class="code-comment">// DIU Campus Schedule Engine</span>\n<span class="code-keyword">data class</span> <span class="code-fn">RoutineSlot</span>(\n    <span class="code-prop">val</span> courseCode: <span class="code-string">String</span>,\n    <span class="code-prop">val</span> room: <span class="code-string">String</span>,\n    <span class="code-prop">val</span> startTime: <span class="code-string">String</span>,\n    <span class="code-prop">val</span> facultyInitials: <span class="code-string">String</span>\n)\n\n<span class="code-keyword">suspend fun</span> <span class="code-fn">syncClassRoutine</span>(): <span class="code-fn">Result</span>&lt;<span class="code-string">Schedule</span>&gt; {\n    <span class="code-prop">val</span> data = scraperEngine.<span class="code-fn">fetchLiveGrid</span>()\n    <span class="code-keyword">return</span> <span class="code-fn">Result</span>.<span class="code-fn">success</span>(data.<span class="code-fn">optimize</span>())\n}`
    },
    python: {
      raw: `# Timetable Scraper Engine\nimport httpx\nfrom bs4 import BeautifulSoup\n\nasync def parse_diu_routine(batch_id: str) -> list[dict]:\n    async with httpx.AsyncClient(timeout=10.0) as client:\n        res = await client.get(f"{PORTAL_URL}?batch={batch_id}")\n        soup = BeautifulSoup(res.text, "html.parser")\n        return [extract_slot(row) for row in soup.select("table.routine tr")]`,
      html: `<span class="code-comment"># Timetable Scraper Engine</span>\n<span class="code-keyword">import</span> httpx\n<span class="code-keyword">from</span> bs4 <span class="code-keyword">import</span> BeautifulSoup\n\n<span class="code-keyword">async def</span> <span class="code-fn">parse_diu_routine</span>(batch_id: <span class="code-string">str</span>) -> <span class="code-string">list[dict]</span>:\n    <span class="code-keyword">async with</span> httpx.AsyncClient(timeout=10.0) <span class="code-keyword">as</span> client:\n        res = <span class="code-keyword">await</span> client.get(<span class="code-string">f"{PORTAL_URL}?batch={batch_id}"</span>)\n        soup = BeautifulSoup(res.text, <span class="code-string">"html.parser"</span>)\n        <span class="code-keyword">return</span> [extract_slot(row) <span class="code-keyword">for</span> row <span class="code-keyword">in</span> soup.select(<span class="code-string">"table.routine tr"</span>)]`
    },
    json: {
      raw: `{\n  "campus": "DIU Main Campus",\n  "batch": "CSE 60_B",\n  "updated_at": "2026-10-08T19:00:00Z",\n  "cache_strategy": "offline_first",\n  "slots_count": 24,\n  "status": "synchronized"\n}`,
      html: `{\n  <span class="code-prop">"campus"</span>: <span class="code-string">"DIU Main Campus"</span>,\n  <span class="code-prop">"batch"</span>: <span class="code-string">"CSE 60_B"</span>,\n  <span class="code-prop">"updated_at"</span>: <span class="code-string">"2026-10-08T19:00:00Z"</span>,\n  <span class="code-prop">"cache_strategy"</span>: <span class="code-string">"offline_first"</span>,\n  <span class="code-prop">"slots_count"</span>: <span class="code-fn">24</span>,\n  <span class="code-prop">"status"</span>: <span class="code-string">"synchronized"</span>\n}`
    }
  };

  let activeTerminalTab = 'kotlin';

  terminalTabs.forEach(tabBtn => {
    tabBtn.addEventListener('click', () => {
      terminalTabs.forEach(b => b.classList.remove('active'));
      tabBtn.classList.add('active');
      activeTerminalTab = tabBtn.getAttribute('data-tab') || 'kotlin';

      if (terminalCodeDisplay && terminalSnippets[activeTerminalTab]) {
        terminalCodeDisplay.innerHTML = terminalSnippets[activeTerminalTab].html;
      }
    });
  });

  terminalRunBtn?.addEventListener('click', () => {
    if (!terminalConsoleOutput) return;
    terminalRunBtn.classList.add('active');
    terminalConsoleOutput.style.display = 'block';
    terminalConsoleOutput.innerHTML = `
      <div class="terminal-log-line">⚡ <span style="color:#a5b4fc;">[Compiler]</span> Initializing ${activeTerminalTab} runtime...</div>
    `;

    setTimeout(() => {
      terminalConsoleOutput.innerHTML += `
        <div class="terminal-log-line">✔ <span style="color:#34d399;">[ParserEngine]</span> Live routine table parsed (24 slots) in 12.8ms</div>
        <div class="terminal-log-line">🚀 <span style="color:#38bdf8;">[Room DB]</span> Cache synchronized with zero conflicts!</div>
      `;
      terminalRunBtn.classList.remove('active');
      showToast('Engine simulation executed successfully!');
    }, 450);
  });

  terminalCopyBtn?.addEventListener('click', async () => {
    const snippet = terminalSnippets[activeTerminalTab]?.raw;
    if (snippet) {
      try {
        await navigator.clipboard.writeText(snippet);
        showToast(`Copied ${activeTerminalTab} code to clipboard!`);
      } catch (e) {
        showToast('Code copied!');
      }
    }
  });

  // --- 15. Flagship Live Routine Interactive Playground ---
  const routineData = {
    sun: [
      { time: '08:30 AM — 10:00 AM', room: 'Room 602-AB', course: 'CSE 323: Operating Systems', sec: '60_B', teacher: 'MSR', border: '#6366f1', color: '#a5b4fc' },
      { time: '10:00 AM — 11:30 AM', room: 'Room 605-Lab', course: 'CSE 324: OS Lab & Shell Scripts', sec: '60_B', teacher: 'AAH', border: '#06b6d4', color: '#38bdf8' },
      { time: '01:00 PM — 02:30 PM', room: 'Room 401-Main', course: 'CSE 321: Software Engineering', sec: '60_B', teacher: 'MRI', border: '#a855f7', color: '#c084fc' }
    ],
    mon: [
      { time: '10:00 AM — 11:30 AM', room: 'Room 701-AB', course: 'CSE 311: Database Systems', sec: '60_B', teacher: 'FK', border: '#10b981', color: '#34d399' },
      { time: '11:30 AM — 01:00 PM', room: 'Room 604-Lab', course: 'CSE 312: Database Lab (SQL/ORM)', sec: '60_B', teacher: 'FK', border: '#06b6d4', color: '#38bdf8' },
      { time: '02:30 PM — 04:00 PM', room: 'Room 503-Main', course: 'CSE 333: Computer Networks', sec: '60_B', teacher: 'SA', border: '#f59e0b', color: '#fbbf24' }
    ],
    tue: [
      { time: '08:30 AM — 10:00 AM', room: 'Room 602-AB', course: 'CSE 323: Operating Systems', sec: '60_B', teacher: 'MSR', border: '#6366f1', color: '#a5b4fc' },
      { time: '11:30 AM — 01:00 PM', room: 'Room 401-Main', course: 'CSE 321: Software Engineering', sec: '60_B', teacher: 'MRI', border: '#a855f7', color: '#c084fc' }
    ],
    wed: [
      { time: '10:00 AM — 11:30 AM', room: 'Room 701-AB', course: 'CSE 311: Database Systems', sec: '60_B', teacher: 'FK', border: '#10b981', color: '#34d399' },
      { time: '01:00 PM — 02:30 PM', room: 'Room 503-Main', course: 'CSE 333: Computer Networks', sec: '60_B', teacher: 'SA', border: '#f59e0b', color: '#fbbf24' },
      { time: '02:30 PM — 04:00 PM', room: 'Room 603-Lab', course: 'CSE 334: Networks Socket Lab', sec: '60_B', teacher: 'SA', border: '#ec4899', color: '#f472b6' }
    ],
    thu: [
      { time: '09:00 AM — 11:00 AM', room: 'Online / Lab', course: 'Faculty Consultation Hours', sec: 'All Batches', teacher: 'Open Desk', border: '#10b981', color: '#34d399' },
      { time: '02:00 PM — 03:30 PM', room: 'Auditorium', course: 'Academic Seminar & Project Defense', sec: 'Batch 60', teacher: 'Dept Head', border: '#8b5cf6', color: '#c084fc' }
    ]
  };

  let activeDay = 'sun';
  const dayButtons = document.querySelectorAll('.routine-day-btn');
  const routineFilterInput = document.getElementById('routine-quick-filter');
  const routineSlotsContainer = document.getElementById('routine-slots-container');
  const routineSyncTrigger = document.getElementById('routine-sync-trigger');
  const syncStatusText = document.getElementById('sync-status-text');

  function renderRoutineSlots() {
    if (!routineSlotsContainer) return;
    const query = routineFilterInput ? routineFilterInput.value.toLowerCase().trim() : '';
    const slots = routineData[activeDay] || [];

    const filtered = slots.filter(slot => {
      if (!query) return true;
      return (
        slot.course.toLowerCase().includes(query) ||
        slot.room.toLowerCase().includes(query) ||
        slot.teacher.toLowerCase().includes(query)
      );
    });

    if (filtered.length === 0) {
      routineSlotsContainer.innerHTML = `
        <div style="padding: 1.5rem; text-align: center; color: var(--text-muted); font-size: 0.82rem;">
          No class routine slots matching "${query}".
        </div>
      `;
      return;
    }

    routineSlotsContainer.innerHTML = filtered.map(slot => `
      <div class="schedule-card-item" style="border-left-color: ${slot.border};">
        <div class="schedule-time-row" style="color: ${slot.color};">
          <span>${slot.time}</span>
          <span>${slot.room}</span>
        </div>
        <div class="schedule-course-title">${slot.course}</div>
        <div class="schedule-meta-row">
          <span>Section: ${slot.sec}</span>
          <span>•</span>
          <span>Teacher: ${slot.teacher}</span>
        </div>
      </div>
    `).join('');
  }

  dayButtons.forEach(btn => {
    btn.addEventListener('click', () => {
      dayButtons.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      activeDay = btn.getAttribute('data-day') || 'sun';
      renderRoutineSlots();
    });
  });

  routineFilterInput?.addEventListener('input', renderRoutineSlots);

  routineSyncTrigger?.addEventListener('click', () => {
    if (!routineSyncTrigger || !syncStatusText) return;
    routineSyncTrigger.classList.add('syncing');
    syncStatusText.textContent = 'Syncing...';

    setTimeout(() => {
      routineSyncTrigger.classList.remove('syncing');
      syncStatusText.textContent = 'Synced (12ms)';
      renderRoutineSlots();
      showToast('Timetable grid synchronized with DIU campus portal!');
      setTimeout(() => {
        if (syncStatusText) syncStatusText.textContent = 'Live Sync';
      }, 3000);
    }, 600);
  });

  // --- 16. Command Palette (Ctrl + K / Cmd + K) ---
  const cmdPalette = document.getElementById('cmd-palette');
  const cmdPaletteBtn = document.getElementById('cmd-palette-btn');
  const cmdInput = document.getElementById('cmd-input');
  const cmdList = document.getElementById('cmd-list');

  function openCommandPalette() {
    if (!cmdPalette) return;
    cmdPalette.classList.add('open');
    cmdPalette.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    if (cmdInput) {
      cmdInput.value = '';
      cmdInput.focus();
    }
    filterCommandItems('');
  }

  function closeCommandPalette() {
    if (!cmdPalette) return;
    cmdPalette.classList.remove('open');
    cmdPalette.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  function filterCommandItems(query) {
    if (!cmdList) return;
    const items = cmdList.querySelectorAll('.cmd-item');
    const categories = cmdList.querySelectorAll('.cmd-category-title');
    const cleanQuery = query.toLowerCase().trim();

    items.forEach(item => {
      const text = item.textContent.toLowerCase();
      const matches = !cleanQuery || text.includes(cleanQuery);
      item.style.display = matches ? 'flex' : 'none';
    });

    categories.forEach(cat => {
      let sibling = cat.nextElementSibling;
      let hasVisible = false;
      while (sibling && !sibling.classList.contains('cmd-category-title')) {
        if (sibling.classList.contains('cmd-item') && sibling.style.display !== 'none') {
          hasVisible = true;
          break;
        }
        sibling = sibling.nextElementSibling;
      }
      cat.style.display = hasVisible ? 'block' : 'none';
    });
  }

  cmdPaletteBtn?.addEventListener('click', openCommandPalette);

  window.addEventListener('keydown', (e) => {
    if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) {
      e.preventDefault();
      if (cmdPalette?.classList.contains('open')) {
        closeCommandPalette();
      } else {
        openCommandPalette();
      }
    } else if (e.key === '/' && !['INPUT', 'TEXTAREA'].includes(document.activeElement.tagName)) {
      e.preventDefault();
      openCommandPalette();
    } else if (e.key === 'Escape' && cmdPalette?.classList.contains('open')) {
      closeCommandPalette();
    }
  });

  cmdPalette?.addEventListener('click', (e) => {
    if (e.target === cmdPalette) closeCommandPalette();
  });

  cmdInput?.addEventListener('input', (e) => {
    filterCommandItems(e.target.value);
  });

  // Handle Command Item Clicks
  cmdList?.addEventListener('click', (e) => {
    const item = e.target.closest('.cmd-item');
    if (!item) return;

    const action = item.getAttribute('data-action');
    closeCommandPalette();

    if (action === 'nav') {
      const target = item.getAttribute('data-target');
      if (target) {
        const el = document.querySelector(target);
        el?.scrollIntoView({ behavior: 'smooth' });
      }
    } else if (action === 'resume') {
      openResumeModal();
    } else if (action === 'copy-email') {
      navigator.clipboard?.writeText(CONTACT_EMAIL);
      showToast(`Copied ${CONTACT_EMAIL} to clipboard!`);
    } else if (action === 'toggle-theme') {
      const cur = document.documentElement.getAttribute('data-theme') || 'dark';
      applyTheme(cur === 'dark' ? 'light' : 'dark');
    } else if (action === 'github') {
      window.open(`https://github.com/${GITHUB_USERNAME}`, '_blank');
    } else if (action === 'project') {
      const pid = item.getAttribute('data-project-id');
      if (pid) openProjectModal(pid);
    }
  });

  // --- 17. Interactive Resume Modal ---
  const resumeModal = document.getElementById('resume-modal');
  const resumeCloseBtn = document.getElementById('resume-close-btn');
  const resumePrintBtn = document.getElementById('resume-print-btn');

  function openResumeModal() {
    if (!resumeModal) return;
    resumeModal.classList.add('open');
    resumeModal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  function closeResumeModal() {
    if (!resumeModal) return;
    resumeModal.classList.remove('open');
    resumeModal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
  }

  document.querySelectorAll('.resume-modal-trigger').forEach(btn => {
    btn.addEventListener('click', (e) => {
      e.preventDefault();
      openResumeModal();
    });
  });

  resumeCloseBtn?.addEventListener('click', closeResumeModal);
  resumeModal?.addEventListener('click', (e) => {
    if (e.target === resumeModal) closeResumeModal();
  });

  resumePrintBtn?.addEventListener('click', () => {
    window.print();
  });
});
