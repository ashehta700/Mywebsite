# Ahmed Shehta – Personal Website

Source code for **[ahmedshehta.online](https://ahmedshehta.online/)**, the portfolio and resume of Ahmed Shehta, a PMP-certified GIS Project Manager and Senior Software Engineer based in Jeddah, Saudi Arabia.

## What's here

| Path | What it is |
| --- | --- |
| `index.html`, `custom-bootstrap.css`, `script.js` | The one-page resume site (Bootstrap 5, AOS, EmailJS contact form) |
| `ghostshield/` | Landing page and download for GhostShield, a screen-share privacy tool |
| `images/` | Photos, project screenshots, certificates and the CV (`ahmed-shehta-cv.pdf`) |
| `robots.txt`, `sitemap.xml`, `llms.txt` | Instructions and summaries for search engines and AI assistants |
| `_redirects` | Netlify redirects (old CV links, `/cv` short link) |

## Running locally

It is a static site, so any static server works:

```bash
python3 -m http.server 8000
# open http://localhost:8000
```

## Deploying

The site is hosted on Netlify and deploys automatically from the `main` branch. The custom domain `ahmedshehta.online` is the primary domain.

When updating the CV, replace `images/ahmed-shehta-cv.pdf` and keep the same file name so existing links keep working.

## Links

- Website: https://ahmedshehta.online/
- LinkedIn: https://www.linkedin.com/in/ahmed-shehta
- GitHub: https://github.com/ashehta700
