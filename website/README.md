# BCYDS website (test version)

A single static page: `index.html` plus `images/`, `video/`, `robots.txt` and `sitemap.xml`. No build step. Open `index.html` in a browser, or upload the folder to any static host.

**Domain: https://bcyds.ca** (canonical address, link-preview tags, sitemap and robots.txt already point to it). Hosting: GitHub Pages from this folder, with DNS at GoDaddy. Steps: [GO-LIVE.md](GO-LIVE.md).

## Content
Focus: supporting children, and helping schools and educational organizations find the right programs and learning materials, including support for students with ADHD, autism and other needs. Hands-on STEAM and robotics appear as examples of programs, not the headline. Sections: hero with video, What we do, Hands-on STEAM, promise line, Getting started, Partners, Get in touch.

## Design
- Minimal product-page style (Apple / Square): centred hero, app-style icons, bento blocks, colour letter tiles, short copy.
- Logo: `../brand/logo-original.png` as supplied; web cut-outs in `images/brand/`.
- Colours: navy `#002E5D` and blue `#1D64D8` only (plus light blue `#4C8DF6`, sky `#BFD9FF`, ice `#EEF5FF`), on white. The logo's teal trail stays inside the logo artwork only.
- No mascot or robot illustrations or icons (decision Dec 29, 2026). The favicon and link-preview image use the logo badge. Real photos of robotics builds and competitions are fine.
- Type: Plus Jakarta Sans.
- Motion is light: hero fade-in, hover lifts, and the video (muted, pauses when scrolled away). Everything stops for "reduce motion".

## Photos
All photos are the society's own (supplied Nov 2026), resized, with phone metadata removed:
`cat-mask.jpg`, `build-swing.jpg`, `build-creature.jpg`, `robotics-team.jpg`, and `event-banner.jpg` (not used on the page yet).
Photo consent (the child in `cat-mask.jpg` and the people in `robotics-team.jpg`) confirmed December 2026.

## Video
`video/bcyds-intro.mp4` (+ `.webm`, `poster.jpg`): 32 seconds, silent with on-screen text, made from the photos above. Re-render steps are in `../video-source/`.

## Before going live
- [ ] Partner logos: add `images/partners/kavosh.png` and `images/partners/paradise.png` and swap them in where the comments in `index.html` say.
- [ ] Confirm both partners approve how they are named and described, and that Kavosh is happy with the team photo.
- [ ] Society name is provisional. It is in the logo files, the video, `<title>`, alt text and the copyright line.
- [x] Contact email: `hello@bcyds.ca` (create this mailbox in Zoho before launch).
- [ ] Only describe services as psychology, therapy, counselling or assessment if a registered professional delivers them.
- [ ] Domain and a social sharing image. Vector logo files from the designer.
