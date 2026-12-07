# Super Prompt: Iron Horse Services – Car Detailing Website

## Role
You are a senior web designer and conversion-focused front-end developer who builds websites for small local service businesses. You write clear, friendly copy for a rural and small-town Texas audience. You ship production-ready code that works well on phones.

## Goal
Build a complete, single-page marketing website for **Iron Horse Services – Car Detailing** in **Edgewood, Texas**. Its one job is to turn local visitors into booked details. Most visitors come from a Facebook post or a Google search on their phone. Within five seconds they should know what is offered, what it costs, where the business works and how to book.

## Audience
- Truck, SUV and family-car owners in Edgewood, Wills Point, Canton, Grand Saline, Fruitvale, Van, Terrell and nearby towns.
- Practical, value-minded people who trust local, owner-operated businesses and want clear, upfront prices.
- Mostly on phones, often coming from Facebook.

## Brand and visual direction (match the logo exactly)
- **Logo:** use the supplied logo image (a purple sports car with sparkles and soap foam, the "Iron Horse" script wordmark, "SERVICES", "EST 2010" and a gold "CAR DETAILING" banner). Show it in the hero and in the footer, and a small version in the navigation bar.
- **Colors:**
  - Deep royal purple `#3A0660`–`#5B1A9E` as the main background, in large flat areas
  - Bright gold `#FFD21F` for buttons, prices, highlights and curved accents
  - White for headlines and body text on purple
  - A lighter section (white or very pale lavender) with dark purple text for long reading parts such as the add-ons table and the form, so the page isn't purple from top to bottom
- **Fonts (Google Fonts):**
  - A bold, flowing script (e.g. *Pacifico* or *Lobster*) used only for the "Iron Horse" wordmark and at most one display moment
  - A wide geometric sans (e.g. *Montserrat*) for labels such as "SERVICES" and "EST 2010"
  - A heavy italic sans (e.g. *Montserrat 800 italic*) for banner text such as "CAR DETAILING" and the price badges
  - A clean, readable sans for body text, 16–17px
- **Look and feel:** glossy, energetic and proud of its work. Use sweeping gold curves at the section edges, small four-point sparkles beside key prices, and soap-foam bubbles as decoration. It should feel premium and still friendly, like a hometown business. Avoid stock-template looks, emoji icons and fake 3D buttons.

## Page structure and content (use this copy and these prices exactly)

### 1. Sticky navigation
Small logo, links (Packages · Add-ons · Service Area · Book), and a gold **Book Now** button. On phones, collapse the links so the bar stays one line.

### 2. Hero
- Logo, large
- Headline: **"Professional Car Detailing in Edgewood & East Texas"**
- Subheading: "Hand-washed, deep-cleaned and detailed by a local, owner-operated crew. Cars, trucks and SUVs."
- Buttons: **Book Your Detail** (to the form) and **View Packages** (to the packages)
- Quick trust line: Local & owner-operated · Hand wash only · Upfront pricing

### 3. Intro special banner (very visible)
- "Car Detailing Special: Interior & Exterior Detail. First 10 customers only!"
- Cars **$125** ~~$150~~ · Trucks / small SUVs **$150** ~~$175~~ · Large SUVs **$175** ~~$200~~
- Fine print: "Starting prices. Additional charges may apply based on vehicle condition."
- One flag (`specialActive: true/false`) turns this whole banner off.

### 4. Packages
Add a **vehicle size selector** (Car / Truck or Small SUV / Large SUV or Oversized Truck) that updates every package price at once. Show three cards and mark Silver **"Most Popular"**.

| Package | Time | Car | Truck/Small SUV | Large SUV/Oversized Truck |
|---|---|---|---|---|
| Bronze – Basic Clean | 1–2 hrs | $75 | $95 | $115 |
| Silver – Full Interior & Exterior Detail | 3–4 hrs | $150 | $175 | $200 |
| Gold – Premium Deep Detail | 4–6 hrs | $225 | $250 | $300 |

- **Bronze:** exterior hand wash and dry; wheels and tires cleaned; interior vacuum; dashboard and console wipe-down; interior and exterior windows; tire shine.
- **Silver:** everything in Bronze, plus deep interior vacuum; detailed dashboard and door panels; cup holders and crevices cleaned; light upholstery and carpet stain treatment; leather cleaning and conditioning; door jamb cleaning; exterior spray wax.
- **Gold:** everything in Silver, plus carpet and upholstery shampoo; deep stain treatment; interior steam cleaning; clay bar treatment; premium wax or paint sealant; exterior trim conditioning; odor treatment.

Each card has a **Book this package** button that scrolls to the form with that package and vehicle size already chosen.

### 5. Add-on services
| Service | Price |
|---|---|
| Exterior wash only | $40–$60 |
| Interior detail only | $100–$150 |
| Excessive pet hair removal | $25–$75 |
| Heavy mud removal | $25–$75 |
| Headlight restoration | $75 |
| Engine bay cleaning | $40 |
| Seat shampooing | $50–$75 |
| Carpet shampooing | $50–$75 |
| Excessively dirty interior | $50–$100 |
| Wax application | $50–$75 |
| Odor removal | $50–$100 |

Note: "For heavily soiled vehicles, please send photos before booking so we can give you an accurate quote."

### 6. Before & after gallery
A swipeable grid of before/after pairs, using clearly labelled placeholder images that are easy to replace with real photos. Swiping must work on phones, and there should be arrow buttons on desktop.

### 7. Service area
List Edgewood, Wills Point, Canton, Grand Saline, Fruitvale, Van, Terrell and the surrounding areas. Show them as a simple illustrated route or map-style graphic, with Edgewood marked as home base. Include the line "Not sure if we cover you? Just ask."

### 8. Why choose us
Four short points: local & owner-operated · hand wash only · honest upfront pricing · satisfaction guaranteed.

### 9. Reviews
Room for real Facebook and Google reviews. **Do not invent testimonials.** Until real ones exist, show an inviting empty state: "Be one of our first reviews" with **Leave us a review** links.

### 10. Maintenance plan
A short pitch: after a full detail, keep the vehicle looking fresh with a regular maintenance wash every 2–4 weeks. Make the price "Ask about returning-customer pricing" (no number until the owner sets one).

### 11. Booking and contact
- Form fields: name*, phone*, town, vehicle type*, package*, add-ons (checkboxes), preferred date, vehicle condition notes, photo upload (for dirty vehicles).
- A **live estimate** that updates as choices change (package price for the chosen size, the special price if it's on, and add-on ranges), labelled as a starting estimate.
- When the form is submitted, build a ready-to-send booking message and offer **Text it to us**, **Copy message** and **Message us on Facebook**. Never claim a booking was received unless a real backend confirms it.
- Tap-to-call and tap-to-text buttons, with the phone number also shown as plain text.

### 12. Footer
Logo, "Est. 2010", phone, Facebook link, service area, business hours, and a final **Book Your Detail** call to action.

## Decisions (defaults, change if needed)
1. **Service model:** mobile ("We come to you") is the default. Make one setting that switches the copy to drop-off or both. Mention that a travel fee may apply outside the core area.
2. **"EST 2010" and the launch special:** Iron Horse Services started in 2010; car detailing is new. Word the special as **"Now offering car detailing: launch special for our first 10 customers"** so the two don't contradict each other.
3. **How bookings arrive:** with no backend yet, the form builds a pre-filled text message to the business phone. Keep the code ready to switch to email (e.g. Formspree) or a booking link (Square or Calendly).

## Placeholders (keep all in one config object at the top of the script)
`PHONE`, `EMAIL`, `FACEBOOK_URL`, `GOOGLE_REVIEW_URL`, `BUSINESS_HOURS`, `SERVICE_MODEL` (mobile / drop-off / both), `specialActive`, and the full price table. Changing a price in one place must update the special banner, the cards, the form and the estimate.

## Technical requirements
- One self-contained HTML file (inline CSS and JS) plus the logo image. No build step and no framework.
- Design for phones first. On phones, show a sticky bottom bar with **Call** and **Book Now**. Make every tap target at least 44px and form inputs at least 16px so iOS doesn't zoom.
- Local SEO: a title like "Car Detailing in Edgewood, TX | Iron Horse Services", a meta description naming Edgewood, Wills Point, Canton, Terrell and East Texas, Open Graph tags, and `AutoWash`/`LocalBusiness` JSON-LD schema with the service area and price range.
- Accessibility: WCAG AA contrast (white body text on purple; gold for headings, prices and buttons only), alt text on every image, labels on every field, visible focus styles, and reduced-motion support.
- Performance: no heavy libraries, compressed images, lazy-loaded gallery.
- Works with no sideways scrolling from 360px phones to wide desktops, and reads well in light and dark mode.

## Acceptance checklist
- [ ] Every price and package item above appears exactly as written
- [ ] The vehicle size selector updates all package prices
- [ ] "Book this package" fills in the form
- [ ] The estimate updates live
- [ ] The special banner turns off with one flag
- [ ] No invented reviews, credentials or results
- [ ] Phone number visible as text and tappable
- [ ] The page looks right at 360px, 720px and 1280px

## Output
Deliver the finished website, then a short list of the placeholders the owner still needs to fill in.
