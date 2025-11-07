# SunSkillet Website

A beautiful, responsive website for SunSkillet premium cast iron cookware.

## Quick Start

### Option 1: Open Directly in Browser (Simplest)
1. Navigate to the `sunskillet_website` folder
2. Double-click `index.html` to open in your default browser
3. The website will load and all pages will work

### Option 2: Using Python Local Server (Recommended)
If you have Python installed (comes pre-installed on macOS):

1. Open Terminal
2. Navigate to the project folder:
   ```bash
   cd /Users/sangeeta/Documents/sunskillet_website
   ```
3. Run the local server:
   ```bash
   python3 server.py
   ```
4. The server will show you two links:
   - **Local access:** `http://localhost:8000` (for your computer)
   - **Network access:** `http://YOUR_IP:8000` (share with others on your WiFi)

## 🌐 Sharing Your Website

### Share on Local Network (Same WiFi)
1. Run `python3 server.py`
2. Share the **Network access** link with anyone on your WiFi
3. They can access it from phones, tablets, or other computers
4. Keep your computer running while sharing

**Example shareable link:** `http://192.168.4.66:8000`

### Deploy Online (Public Access)
For sharing with anyone in the world, see **SHARING.md** for deployment options:
- **Netlify** (easiest - drag & drop)
- **GitHub Pages** (free hosting)
- **Vercel** (fast deployment)
- **Surge.sh** (simple CLI)

See `SHARING.md` for detailed instructions!

### Option 3: Using Node.js (if you have Node.js installed)
1. Install http-server globally (one-time):
   ```bash
   npm install -g http-server
   ```
2. Navigate to the project folder:
   ```bash
   cd /Users/sangeeta/Documents/sunskillet_website
   ```
3. Run the server:
   ```bash
   http-server -p 8000
   ```
4. Open your browser and visit:
   ```
   http://localhost:8000
   ```

## Website Structure

- `index.html` - Homepage
- `catalog.html` - Product catalog (10" Skillet, 6qt Dutch Oven, Universal Lid)
- `about.html` - About the company
- `caring.html` - Care instructions for cast iron cookware
- `recipes.html` - Recipe collection
- `styles.css` - All styling
- `script.js` - Interactive features

## Features

- ✅ Fully responsive design (mobile, tablet, desktop)
- ✅ Modern, beautiful UI
- ✅ Interactive recipe filters
- ✅ Mobile-friendly navigation
- ✅ Smooth animations and transitions
- ✅ Production-ready code

## Browser Compatibility

Works on all modern browsers:
- Chrome/Edge (latest)
- Firefox (latest)
- Safari (latest)
- Mobile browsers

## Notes

- All file paths are relative, so the website works when opened directly or from a server
- No build process required - just open and go!
- External fonts are loaded from Google Fonts (requires internet connection)

## Troubleshooting

**If pages don't load:**
- Make sure all files are in the same folder
- Try using Option 2 (Python server) instead of opening directly
- Check browser console for any errors (F12)

**If styles don't load:**
- Ensure `styles.css` is in the same folder as HTML files
- Check that file names match exactly (case-sensitive on some systems)

