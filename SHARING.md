# How to Share Your SunSkillet Website

## 🌐 Option 1: Share on Local Network (Same WiFi)

Perfect for sharing with friends, family, or colleagues on the same network.

### Steps:

1. **Start the server:**
   ```bash
   python3 server.py
   ```

2. **The server will display your shareable link:**
   ```
   🌐 Network access: http://192.168.1.XXX:8000
   ```

3. **Share this link** with anyone on your WiFi network:
   - They can open it in any browser
   - Works on phones, tablets, laptops
   - No internet required (just same WiFi)

4. **Important:** Keep your computer running and the server active while sharing

### Troubleshooting:
- **Can't access from other devices?** 
  - Make sure both devices are on the same WiFi network
  - Check your firewall settings (may need to allow port 8000)
  - Try disabling VPN if active

---

## 📦 Option 2: Deploy to Free Hosting (Public Access)

Make your website accessible from anywhere in the world!

### A. Netlify (Recommended - Easiest)

1. **Create account:** Go to [netlify.com](https://netlify.com) and sign up (free)

2. **Deploy:**
   - Drag and drop your `sunskillet_website` folder onto Netlify
   - Or connect to GitHub and auto-deploy
   - Your site will be live in seconds!

3. **Get your link:** You'll get a URL like `sunskillet-123.netlify.app`

### B. GitHub Pages (Free)

1. **Create a GitHub repository:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin YOUR_REPO_URL
   git push -u origin main
   ```

2. **Enable GitHub Pages:**
   - Go to repository Settings → Pages
   - Select main branch
   - Your site will be at `YOUR_USERNAME.github.io/REPO_NAME`

### C. Vercel (Free)

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Deploy:**
   ```bash
   cd /Users/sangeeta/Documents/sunskillet_website
   vercel
   ```

3. **Follow prompts** - your site will be live!

### D. Surge.sh (Free)

1. **Install Surge:**
   ```bash
   npm install -g surge
   ```

2. **Deploy:**
   ```bash
   cd /Users/sangeeta/Documents/sunskillet_website
   surge
   ```

3. **Choose a domain** (or use their free subdomain)

---

## 📧 Option 3: Share Files Directly

If you just want to share with a few people:

1. **Zip the folder:**
   - Right-click `sunskillet_website` folder
   - Select "Compress"
   - Share the `.zip` file

2. **Recipients can:**
   - Extract the zip
   - Open `index.html` in their browser
   - Or run `python3 server.py` if they have Python

---

## 🔒 Security Notes

- **Local network sharing:** Only accessible to devices on your WiFi
- **Public hosting:** Accessible to anyone with the link
- **No sensitive data:** This is a static website, safe to share

---

## 🚀 Quick Start Commands

**Start local server (network accessible):**
```bash
python3 server.py
```

**Get your IP address:**
```bash
ifconfig | grep "inet " | grep -v 127.0.0.1
```

**Test if server is running:**
Open browser and visit: `http://localhost:8000`

---

## 💡 Pro Tips

- **Custom domain:** Most hosting services let you use your own domain
- **HTTPS:** Free SSL certificates included with most hosting
- **Updates:** Just push changes to update your live site
- **Analytics:** Add Google Analytics to track visitors

