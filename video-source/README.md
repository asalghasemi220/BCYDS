# Intro video source

`scene.html` is a scripted 32-second animation built from the site's photos and logo files. `render.js` captures it frame by frame with Playwright.

To re-render (for example after the society name or photos change):

```
cd video-source
npm install
node render.js full          # writes frames/00000.jpg ... frames/00959.jpg
ffmpeg -y -framerate 30 -i frames/%05d.jpg -c:v libx264 -preset slow -crf 23 -pix_fmt yuv420p -movflags +faststart -an ../website/video/bcyds-intro.mp4
ffmpeg -y -framerate 30 -i frames/%05d.jpg -c:v libvpx-vp9 -b:v 0 -crf 38 -row-mt 1 -pix_fmt yuv420p -an ../website/video/bcyds-intro.webm
ffmpeg -y -i frames/00585.jpg -q:v 3 ../website/video/poster.jpg   # the "right program" scene
rm -rf frames
```

`node render.js test` writes a few still frames instead, for a quick check. The video is silent with on-screen text; it can be replaced with real classroom footage later.
