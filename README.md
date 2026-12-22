<<<<<<< HEAD
=======
 HEAD
>>>>>>> origin/main
# Le Mans Autoworks Uganda — website (version 2)

*Driven by precision. Powered by passion.*

A static website: open `index.html` in a browser to preview it, or upload the whole folder to any web host. It needs no server code and no build step to run.

## What changed in version 3

- **Sharper video, all nine clips used.** Every background now uses the full-quality footage (Full HD where the source allows), with a lighter copy served automatically to phones and slow connections. Videos load only when they are about to appear on screen and pause when scrolled away.
  - Home hero: four clickable chapters (night drive, open road, sunset, behind the wheel).
  - Services: red car close-up. Health check: rev counter. Team: SUV reveal. About: sunset drive. Contact: night drive.
  - Facility: workshop footage and a driver's-view road test. Fleets: open road. Reviews: driver's view. Booking: behind the wheel.
- **Interactive and 3D elements** (CSS 3D, so they stay light; the 3D wheel is the only WebGL scene):
  - a 3D ring of the 24 car brands that you can drag; clicking a brand starts a booking with that make already chosen
  - team cards that flip over to show each technician's skills and a "Book with" button
  - a 3D floor plan of the workshop on the Facility page; clicking an area shows its photo and description
  - photos tilt towards the pointer with a soft glare, and photos can be clicked to enlarge
  - a light that follows the pointer on the dark sections, and gentle parallax on the hero footage
- **Home link** added to the menu.
- **Client logos**: real logos with backgrounds removed, trimmed and sized evenly, on white tiles.

## What changed from the first draft

- **Real imagery only.** All AI/CGI images are gone. The backgrounds are real video footage (a car on the road, a car being worked on, the dashboard), and the photos are real workshop photography from Unsplash (free licence, see "Photo credits" below).
- **New slogan**: "Driven by precision. Powered by passion."
- **Interactive 3D wheel** for the free 20-point health check (home page and `health-check.html`). Visitors can drag to turn it and tap the numbered points. On browsers without 3D support it shows a photo instead.
- **Booking in six steps**: services, then car brand (chosen by logo), then **preferred technician** (sorted by who covers the chosen services), date, details and review. The finished booking is sent to the workshop on WhatsApp.
- **New pages**: Meet the team, Explore the facility, Corporate fleets (with the client logo wall), Reviews, Free 20-point health check.
- **New services**: car wash, engine & interior steaming, spray painting, detailing & polishing, air conditioning, spare parts, modifications, suspension.
- **24 car brands** shown by logo: in a moving strip on the home page and in the booking form.
- The old `work.html` now redirects to `facility.html`.

## Before going live: please replace

1. **Reviews**: the reviews on the home page and `testimonials.html` are placeholders (names, words and photos). Replace them with real customer reviews in `src/data.py` → `REVIEWS`. Publishing invented reviews as real ones is misleading and can breach consumer-protection rules.
2. **Team photos**: add them to `assets/images/team/` (file names listed in the README there). Initials show until a photo is added.
3. **Client logos**: confirm each company is happy for its logo to appear. Two need a check: the logo supplied as "Metal and Wood" is the KCL Group logo, and both Trans Africa Assurance and Trans Africa Insurance Brokers are shown.
5. **The 20 health-check points** (`src/data.py` → `HEALTH`) are a standard list. Adjust them to match what the workshop actually checks.
6. The **4.8 Google rating** comes from the first draft. Update it if it has changed.

## Editing content

All text, services, technicians, brands, clients and reviews are in **`src/data.py`**. After editing, rebuild the pages:

```bash
cd src
python3 build.py      # needs Python 3.10+ and the icon packages (see below)
```

`build.py` reads its icons from `npmw/node_modules` (lucide-static and simple-icons). To set them up:
`mkdir npmw && cd npmw && npm install lucide-static simple-icons`.
For small text changes you can also edit the `.html` files directly.

The 3D wheel source is `src/wheel3d.js`. It is bundled into `assets/js/wheel3d.js` with esbuild:
`npx esbuild src/wheel3d.js --bundle --minify --format=iife --outfile=assets/js/wheel3d.js` (needs `npm install three esbuild`).

## Files

- `assets/css/site.css`: all styles. `fonts.css` holds the embedded Barlow fonts (SIL Open Font License); `brands.css` holds the car logos.
- `assets/js/site.js`: menu, video hero, booking form, sliders, facility tour and gallery.
- `assets/js/wheel3d.js`: the 3D wheel (three.js, MIT licence).
- `assets/video2/`: nine background videos, each as `-hd.mp4` (desktop), `-sd.mp4` (phones) and `-poster.jpg`.

## Photo credits

Photos are hot-linked from Unsplash (`images.unsplash.com`) under the Unsplash License, which allows free commercial use without attribution. The photo IDs are in `src/data.py`. If a photo ever stops loading, the site automatically shows a local workshop still instead. For best speed and reliability, download the photos you keep and store them in `assets/images/`.

Car brand logos are trademarks of their owners. They are shown only to say which makes the workshop services.
<<<<<<< HEAD

## Website Screenshots

### Home Page
![Le Mans Autoworks Home](screenshots/home.png)

### About Us
![About Us](screenshots/about.png)

### Corporate Fleets
![Corporate Fleets](screenshots/corporate-fleets.png)

### Our Facility
![Our Facility](screenshots/facility.png)

### Meet the Team
![Our Team](screenshots/team.png)

### Customer Reviews
![Customer Reviews](screenshots/reviews.png)

### Contact Page
![Contact Page](screenshots/contact.png)

### Mobile View
![Mobile Contact Page](screenshots/contact-mobile.png)
=======
# lemans-autoworks
origin/main
>>>>>>> origin/main
