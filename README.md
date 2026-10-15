<div align="center">

# ⚡ Portfolio Maker
### Modern, High-Performance & Fully Customizable Developer Portfolio Template

[![GitHub license](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat&logo=css3&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/Vanilla%20JS-F7DF1E?style=flat&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)
[![Lighthouse 100](https://img.shields.io/badge/Lighthouse-100%2F100-success.svg)](https://pagespeed.web.dev/)

An ultra-modern, glassmorphic, and dynamic portfolio template designed for developers, software engineers, and designers.  
**Zero dependencies**, **no build steps**, and **100% free to host** on GitHub Pages, Vercel, or Netlify.

[🌐 View Live Demo](https://likhon545466.github.io/Portfolio/) · [🚀 Quick Start](#-quick-start-in-3-steps) · [🛠️ Customization Guide](#️-complete-customization-guide) · [🌐 Free Deployment](#-1-click-free-deployment) · [🇧🇩 বাংলা গাইড](#-বাংলা-সংক্ষিপ্ত-নির্দেশিকা-quick-bangla-guide)

---

</div>

## 📸 Preview Highlights

- **Dark & Light Mode** with smooth glassmorphism and local storage persistence.
- **Live GitHub API Feed** showing real-time profile stats, follower count, and public repositories.
- **Interactive Terminal & Code Runner** displaying custom multi-language code snippets.
- **Project Showcase with Dynamic Filters & Quick-View Modals** for in-depth case studies.
- **Interactive Command Palette** accessible with `Cmd+K` / `Ctrl+K` or `/`.
- **Integrated Resume Viewer & Print Trigger** for instant CV sharing.
- **Working Contact Form** ready for Formspree or Web3Forms email forwarding.
- **100% Mobile Responsive** with a silky-smooth slide-out navigation drawer.

---

## 🌟 Key Features

| Feature | Description |
| :--- | :--- |
| **⚡ Blazing Fast** | Pure HTML5, modern CSS3 tokens, and Vanilla ES6+ JS. No React/Vue/Node build bloat. Instant cold load. |
| **🌓 Adaptive Theming** | Elegant Obsidian Dark Mode by default with a high-contrast Light Mode, saving user preference in `localStorage`. |
| **🐙 Live GitHub Sync** | Just plug in your GitHub username to automatically fetch your profile info and public repo statistics. |
| **🎨 3D Interactive UI** | Card tilt physics, spotlight cursor glow, micro-interactions, and marquee animations. |
| **🔍 Filterable Portfolio** | Categorize projects (Mobile, Web, Full-Stack, Tools) and open detail modals with full feature breakdowns. |
| **⌨️ Power-User Command Palette** | Press `Ctrl+K` (or `Cmd+K` / `/`) to jump anywhere, switch themes, or copy contact info instantly. |
| **📬 Contact Form Ready** | Built-in contact form structure ready for Formspree, Web3Forms, or custom email handlers with instant toast notifications. |
| **🎯 Production SEO & Social Cards** | Pre-configured OpenGraph tags, Twitter Summary Cards, and Schema.org JSON-LD for top Google search visibility. |

---

## 📁 Repository Structure

```text
Portfolio-Maker/
├── assets/
│   ├── avatar.jpg          # Your main profile photo (replace with yours)
│   ├── avatar.webp         # Optimized webp avatar version
│   └── favicon.svg         # Modern vector favicon & touch icon
├── index.html              # Main webpage structure & all customizable content
├── style.css               # Comprehensive design tokens, glassmorphism & responsive CSS
├── script.js               # Interactive features, GitHub API sync, modals & shortcuts
├── .gitignore              # Standard git ignore rules
├── LICENSE                 # MIT License (Free for personal & commercial use)
└── README.md               # Complete customization & deployment documentation
```

---

## ⚡ Quick Start (in 3 Steps)

### 1. Fork or Clone the Repository
```bash
git clone https://github.com/Likhon545466/Portfolio-Maker.git my-portfolio
cd my-portfolio
```
*(Or click the **Use this template** / **Fork** button at the top right of this repository)*

### 2. Set Your GitHub Username
Open `script.js` and update line 7 with your GitHub handle:
```javascript
const GITHUB_USERNAME = 'YourGitHubUsername';
```

### 3. Open in Browser
Double-click `index.html` or open it with VS Code Live Server. **You're up and running!**

---

## 🛠️ Complete Customization Guide

Customizing this template is straightforward. Everything is modular and well-commented.

### 1. Basic Information & SEO (`index.html`)

Open `index.html` and edit lines 8–50:

- **Page Title & Meta Descriptions**:
  ```html
  <title>Your Name | Full-Stack Software Engineer</title>
  <meta name="description" content="Personal Portfolio of Your Name — Software Engineer specializing in...">
  <meta name="author" content="Your Name">
  ```
- **Social Media Share Cards (OpenGraph & Twitter)**:
  ```html
  <meta property="og:title" content="Your Name | Portfolio">
  <meta property="og:description" content="Explore my projects, engineering background, and experience.">
  <meta property="og:url" content="https://yourusername.github.io/portfolio/">
  ```
- **Schema.org JSON-LD (Lines 40–70)**:
  Update the `"name"`, `"jobTitle"`, `"url"`, and `"sameAs"` links so Google recognizes you in search results.

---

### 2. Profile Photo & Favicon (`assets/`)

1. Replace `assets/avatar.jpg` with a square photo of yourself (recommended: `800x800px`, compressed JPG or WebP).
2. Replace `assets/favicon.svg` with your own initials or logo (or use any free SVG icon from [Heroicons](https://heroicons.com) or [Lucide](https://lucide.dev)).

---

### 3. Hero Section (`index.html` ~Line 175)

Customize your introductory banner:

- **Status Badge**:
  ```html
  <span class="hero-badge">
    <span class="pulse-dot"></span> Available for New Opportunities
  </span>
  ```
- **Your Name & Tagline**:
  ```html
  <h1 class="hero-title">
    Hello, I'm <span class="gradient-text">Your Name</span>
  </h1>
  <p class="hero-subtitle">
    I build scalable mobile apps, robust backends, and elegant web solutions.
  </p>
  ```
- **Call-to-Action Buttons & Social Links**:
  Update the links to your **GitHub**, **LinkedIn**, **Email**, and **Resume**.

---

### 4. Live GitHub API Sync (`script.js` ~Line 7)

Open `script.js` and change:
```javascript
const GITHUB_USERNAME = 'your-github-username';
```
This automatically fetches:
- Your real-time public repositories count
- Your follower count
- Live repository cards sorted by recently updated
- Direct links to your GitHub profile and repositories

---

### 5. About Me & Stats (`index.html` ~Line 370)

- Write your short engineering story, career focus, and education.
- Update the counter highlight cards:
  ```html
  <div class="stat-card">
    <div class="stat-number">3+</div>
    <div class="stat-label">Years of Experience</div>
  </div>
  <div class="stat-card">
    <div class="stat-number">15+</div>
    <div class="stat-label">Production Projects</div>
  </div>
  ```

---

### 6. Tech Stack & Skills (`index.html` ~Line 580)

Organize your skills across clear categories:
- **Mobile Development**: Android (Kotlin, Jetpack Compose), Flutter, React Native, iOS (Swift)
- **Frontend & Web**: HTML5, CSS3/Sass, JavaScript/TypeScript, React, Next.js, Tailwind
- **Backend & APIs**: Python, Node.js, Go, Express, FastApi, GraphQL, REST
- **Database & Cloud**: PostgreSQL, SQLite, Firebase, MongoDB, Docker, AWS, GCP
- **Tools & DevOps**: Git, GitHub Actions, Linux, Figma, Postman

---

### 7. Featured Projects & Quick-View Modals

#### A. In `index.html` (~Line 856):
Add or edit project cards under the `<section id="projects">`. Each card has a `data-category`:
```html
<article class="project-card" data-category="mobile" data-project-id="my-project">
  <div class="project-badge">Featured</div>
  <h3 class="project-title">My Awesome App</h3>
  <p class="project-desc">A brief one-sentence description of the project.</p>
  <div class="project-tags">
    <span class="tag">Flutter</span>
    <span class="tag">Firebase</span>
  </div>
  <div class="project-links">
    <a href="https://github.com/..." target="_blank" class="project-link-btn">GitHub</a>
    <button class="project-modal-btn" data-project-id="my-project">Details</button>
  </div>
</article>
```

#### B. In `script.js` (~Line 420):
Add the rich details for the quick-view modal in `projectDetailsMap`:
```javascript
'my-project': {
  title: 'My Awesome App',
  desc: 'Detailed overview of the problem, architecture, and solution.',
  tags: ['Flutter', 'Firebase', 'State Management'],
  features: '• Offline caching\n• Real-time notifications\n• Zero-latency sync',
  repo: 'https://github.com/yourusername/my-project',
  previewGradient: 'linear-gradient(135deg, #09182b, #112540)'
}
```

---

### 8. Interactive Terminal Code Snippets (`script.js` ~Line 642)

Under `terminalSnippets` in `script.js`, replace the demo code snippets with code in your favorite programming language (Kotlin, Python, JavaScript, TypeScript, Go, Rust, etc.):
```javascript
const terminalSnippets = {
  javascript: {
    raw: `// Your sample code here...`,
    html: `<span>// Syntax highlighted code here...</span>`
  }
};
```

---

### 9. Experience & Education Timeline (`index.html` ~Line 1457)

Update the vertical timeline with your own milestones:
- Job titles & internships
- University degree & major
- Notable extracurricular or hackathon achievements

---

### 10. Contact Form Setup (`index.html` ~Line 1592)

You can receive messages directly in your email inbox using **Formspree** (100% free):

1. Register at [formspree.io](https://formspree.io/) and create a new contact form.
2. Replace the form `action` attribute in `index.html`:
   ```html
   <form id="contact-form" action="https://formspree.io/f/YOUR_FORM_ID" method="POST">
   ```
3. Update the quick email copy button in `script.js` line ~895:
   ```javascript
   navigator.clipboard?.writeText('your-email@example.com');
   ```

---

### 11. Changing Theme Colors (`style.css` ~Line 7)

Want a purple, emerald, rose, or ocean blue aesthetic?  
Simply change the `:root` variables at the top of `style.css`:

```css
:root {
  /* Change primary color (Default: Modern Indigo #6366f1) */
  --primary: #10b981;             /* Emerald Green */
  --primary-rgb: 16, 185, 129;
  --primary-glow: rgba(16, 185, 129, 0.35);

  /* Change secondary accent (Default: Cyan #06b6d4) */
  --secondary: #3b82f6;           /* Sky Blue */
  --secondary-rgb: 59, 130, 246;
}
```
All buttons, gradients, glow shadows, borders, and hover states will automatically adjust across the entire website!

---

## 🌐 1-Click Free Deployment

You can host your customized portfolio for **$0 / forever** with any of these providers:

### Option 1: GitHub Pages (Recommended)
1. Commit and push your changes to your GitHub repository:
   ```bash
   git add .
   git commit -m "Customize my portfolio"
   git push origin main
   ```
2. On GitHub, navigate to **Settings** > **Pages** (under the Code and automation sidebar).
3. Under **Build and deployment > Source**, select **Deploy from a branch**.
4. Set the branch to `main` and folder to `/ (root)`, then click **Save**.
5. Within 60 seconds, your site is live at:  
   `https://<your-username>.github.io/<repo-name>/`

---

### Option 2: Vercel
1. Go to [vercel.com](https://vercel.com/) and click **Add New Project**.
2. Select your `Portfolio-Maker` repository.
3. Framework Preset: **Other** (Leave Root Directory as `./`).
4. Click **Deploy**. Your portfolio will be live with free global CDN and automatic HTTPS!

---

### Option 3: Netlify
1. Go to [netlify.com](https://netlify.com/) and drag-and-drop your project folder, OR connect your GitHub repository.
2. Build command: *(leave blank)*. Publish directory: `.`.
3. Click **Deploy Site**.

---

## ⌨️ Power-User Keyboard Shortcuts

| Shortcut | Action |
| :--- | :--- |
| `Ctrl + K` or `Cmd + K` | Open Command Palette |
| `/` | Quick-open Command Palette (when not in an input field) |
| `Esc` | Close any active modal, drawer, or palette |
| `Tab` | Accessible focus-visible navigation across all interactive elements |

---

## 🇧🇩 বাংলা সংক্ষিপ্ত নির্দেশিকা (Quick Bangla Guide)

নিজের পোর্টফোলিও তৈরি করতে নিচের ধাপগুলো অনুসরণ করুন:

1. **GitHub এ Fork বা Clone করুন:**
   ```bash
   git clone https://github.com/Likhon545466/Portfolio-Maker.git
   ```
2. **GitHub ইউজারনেম পরিবর্তন করুন:**
   `script.js` ফাইলের ৭ নম্বর লাইনে `const GITHUB_USERNAME = 'Likhon545466';` এর জায়গায় আপনার নিজের GitHub Username বসিয়ে দিন। এটি স্বয়ংক্রিয়ভাবে আপনার রিয়েল-টাইম GitHub প্রোফাইল ও রিপোসিটরি ডাটা ফেচ করবে।
3. **নিজের ছবি ও তথ্য দিন:**
   - `assets/avatar.jpg` এর জায়গায় আপনার নিজের প্রোফাইল পিকচার দিন।
   - `index.html` এ আপনার নাম, পদবী, বায়ো, স্কিল এবং প্রজেক্টের নাম ও লিংক বসিয়ে দিন।
4. **কালার পরিবর্তন (ঐচ্ছিক):**
   `style.css` এর শুরুতে `:root` এ `--primary` ও `--secondary` কালার কোড পরিবর্তন করে আপনার পছন্দের থিম কালার দিতে পারেন।
5. **বিনামূল্যে লাইভ পাবলিশ করুন (GitHub Pages):**
   - GitHub রিপোজিটরির **Settings** > **Pages** এ যান।
   - **Branch** হিসেবে `main` এবং ফোল্ডার `/ (root)` সিলেক্ট করে **Save** দিন।
   - ১ মিনিটের মধ্যেই আপনার পোর্টফোলিও লাইভ হয়ে যাবে!

---

## 🤝 Contributing

Contributions, feedback, and feature suggestions are always welcome!
If you build something cool with this template, feel free to submit a PR or open an issue to showcase your portfolio.

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for more details. Free for both personal and commercial use with attribution.

---

<div align="center">

Crafted with care by [Raisul Islam Likhon](https://github.com/Likhon545466)  
⭐ **If you find this template helpful, please give it a star on GitHub!** ⭐

</div>
