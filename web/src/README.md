# 3D arm source

`arm.js` draws the robot arm on the home page with [three.js](https://threejs.org/) (MIT). The site uses the built file, `web/arm.js`, so building the site needs only Python.

After changing `arm.js`, run `npm install` and `npm run build` in this folder.

`parts.js` holds the materials and machine parts. `stills.js` draws the category pictures in `web/img/`; bundle it the same way, open it in a page and save what `draw('model')` and the other names return.

Everything here is an original generic design and does not show a real product. Without WebGL the page shows `web/arm.webp`, a still of the same scene without the numbers, which the page adds as text. If the arm changes, render that picture again and update `JOINTS` in `scripts/web.py`.

Third-party files on the website: three.js (MIT, `web/licenses/three.txt`) and the Hanken Grotesk font (SIL OFL 1.1, `web/fonts/OFL.txt`).

`web/logo.svg` is the logo; `ICON` in `scripts/web.py` is its small version. `web/og-en.jpg` and `web/og-zh.jpg` are the share images. They show no project counts, so they do not go out of date.
