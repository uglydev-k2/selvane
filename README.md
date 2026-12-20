# Selvane

A scroll-driven 3D website for **Selvane**, a made-up small hotel on a sandstone cliff at Kesi Point. The hotel, its rooms, prices and availability are all invented for a design demo. It has no reviews, and none are faked.

When you scroll, a camera flies in from the sea, past the cliff to the pool, and into Room 9. A second scroll scene plays one day at the hotel, from dawn to night. Below that are the rooms, an availability calendar with nightly prices, and a short request form.

## Run it

There is no build step. Serve the folder over HTTP: the page loads its textures by fetch, so opening it as a `file://` URL will not work.

```bash
python3 -m http.server 5340
```

Then open http://localhost:5340.

## How it is put together

- `index.html` holds all the HTML, CSS and JavaScript.
- `vendor/` has Three.js r128 with the example scripts it uses (Sky, Water, GLTFLoader, RGBELoader, Lensflare and the post-processing passes).
- `assets/tex/` holds the ground, cliff and building textures as WebP. `assets/models/` holds the scanned props as glTF. `assets/sky/` holds the sky photo and its HDR.
- `assets/img/` has pre-rendered stills. The poster shows straight away, and the 3D fades in over it once it has loaded.
- Each 3D file is tried three times (at once, after 1 s and after 3 s). If one still fails, the scene uses a stand-in instead: a flat colour for a texture, a drawn sky for the sky photo, or nothing for a prop. So a weak connection never loses the whole flight.
- `tools/build_publish.py` writes `publish/`, a copy that leaves out the binary models and HDR and loads Three.js and the fonts from CDNs.

To give the hotel a real WhatsApp number, set `WHATSAPP` near the top of the booking script in `index.html`.

## Credits

- [Three.js](https://threejs.org) r128, MIT licence (see `vendor/LICENSE-three.txt`). `vendor/waternormals.jpg` comes from the Three.js examples.
- Textures, models and the sky HDRI are from [Poly Haven](https://polyhaven.com), CC0.
- [Gloock](https://github.com/duartp/gloock) and [Commissioner](https://github.com/kosbarts/Commissioner) fonts, SIL Open Font License 1.1 (see `fonts/`).
