# QuantumChain — Supply Chain Optimization Website

A high-end, scroll-driven website for **QuantumChain**, featuring a 192-frame canvas animation synced to scroll, animated text panels, and a team section reveal.

---

## 📁 Project Structure

```
supply chain website/
├── index.html          ← Main webpage (all HTML, CSS, and JS in one file)
├── server.py           ← One-command local server (auto-opens browser)
├── group-photo.jpeg    ← Team photo used in the team section
├── scrolleffect2/      ← 192 WebP animation frames (frame_000001.webp … frame_000192.webp)
└── README.md           ← You are here
```

---

## 🚀 How to Run (for anyone who clones this)

> ⚠️ **You cannot open `index.html` by double-clicking it.** The browser blocks loading local images from a `file://` page. You must run a local server — it takes **one command**.

### Requirements
- **Python 3** (already installed on macOS/Linux; [download for Windows](https://www.python.org/downloads/))
- No npm, no node, no dependencies. That's it.

---

### Option A — Easiest: use the included `server.py`

```bash
python3 server.py
```

This automatically:
- Starts the server on port **8765**
- Opens **http://localhost:8765** in your default browser

Stop it with `Ctrl+C`.

---

### Option B — Manual one-liner

```bash
# macOS / Linux
python3 -m http.server 8765 --directory "/path/to/supply chain website"

# Windows (Command Prompt)
python -m http.server 8765
```

Then open **http://localhost:8765** in your browser.

---

### Option C — VS Code Live Server (no terminal needed)

1. Install the [Live Server extension](https://marketplace.visualstudio.com/items?itemName=ritwickdey.LiveServer) in VS Code
2. Right-click `index.html` → **"Open with Live Server"**

---

## 🎬 How the scroll animation works

| Feature | Details |
|---|---|
| Frames | 192 WebP images in `scrolleffect2/` |
| Format | WebP (28% smaller than original JPGs) |
| Canvas | Fills the full viewport, cover-fit |
| Scroll binding | `window.scroll` → `requestAnimationFrame` |
| Loader | Dismissed after 20 frames load (~fast) |
| Text panels | 3 panels fade in/out at scroll ⅓ intervals |
| Team reveal | IntersectionObserver fires when section enters viewport |

---

## 🛠 Sharing with others

### Push to GitHub (recommended)

```bash
# 1. Create a new repo on github.com, then:
cd "supply chain website"

git init
git add .
git commit -m "Initial commit — QuantumChain website"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
```

> Replace `YOUR_USERNAME/YOUR_REPO` with your actual GitHub repo URL.

### After they clone it

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
python3 server.py
```

The site opens automatically at **http://localhost:8765** ✅

---

## 🌐 Hosting online (so no one needs to run a server)

For a **public link anyone can visit**, deploy for free on one of these:

| Platform | How |
|---|---|
| **GitHub Pages** | Push to GitHub → Settings → Pages → Deploy from branch `main` |
| **Netlify** | Drag-and-drop the project folder on [netlify.com/drop](https://app.netlify.com/drop) |
| **Vercel** | `npx vercel` in the project folder |

> **Note:** GitHub Pages has a **100 MB file size limit per file** and a **1 GB repo limit**. The `scrolleffect2/` folder is ~50 MB total so it fits fine on all platforms.

---

## 📦 Tech Stack

- Pure **HTML + CSS + Vanilla JS** — zero dependencies, zero build step
- Google Fonts: Chakra Petch, Barlow Condensed, Barlow
- Canvas API for frame animation
- IntersectionObserver for section reveals

---

*Built by the QuantumChain team · 2025*
