# Deployment Guide - Smart Billing System

## Quick Start: Deploy to Streamlit Cloud (FREE)

### Step 1: Push Code to GitHub
1. Create a GitHub repository (if you haven't already)
2. Push this project to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Smart Billing System"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Click "New app"
3. Select your GitHub repository
4. Choose branch: `main`
5. Set main file path: `app.py`
6. Click "Deploy"

**That's it!** Your app is now live and accessible on mobile 🎉

---

## Mobile Access

Once deployed, you'll get a URL like: `https://your-app-name.streamlit.app`

### Access on Mobile:
- **iPhone/iPad**: Open the URL in Safari
- **Android**: Open the URL in Chrome or your browser
- **Progressive Web App**: Add the URL to your home screen for app-like experience

---

## Alternative: Deploy Locally (for testing)

Run locally before deploying:
```bash
streamlit run app.py
```

Then use your machine's IP address or ngrok to access from mobile:
```bash
# Install ngrok: npm install -g ngrok
ngrok http 8501
```

---

## Environment Variables (if needed)

If you add API keys or secrets:
1. In Streamlit Cloud dashboard, go to App settings
2. Add secrets in the "Secrets" section
3. Access in code with: `st.secrets["your_key"]`

---

## Performance Tips for Mobile

✅ Already optimized in app.py:
- Centered layout with max-width
- Minimal sidebar
- Auto-refresh enabled
- Mobile-friendly font sizes
- Responsive tables

---

## Cost
✅ **FREE** tier available:
- Up to 3 apps deployed
- Streamlit handles hosting
- No credit card required

## Support
- [Streamlit Docs](https://docs.streamlit.io)
- [Deployment FAQ](https://docs.streamlit.io/deploy/streamlit-cloud)
