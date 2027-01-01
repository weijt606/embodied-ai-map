# 3D arm source

`arm.js` draws the robot arm on the home page with [three.js](https://threejs.org/) (MIT). The site uses the built file, `web/arm.js`, so building the site needs only Python.

After changing `arm.js`, run `npm install` and `npm run build` in this folder.

The arm is an original generic design. Without WebGL the page shows `web/arm.webp`, a still of the same scene without the numbers, which the page adds as text. If the arm changes, render that picture again and update `JOINTS` in `scripts/web.py`.
