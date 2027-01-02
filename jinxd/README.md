# jinxd.net site

From the repository root, run `python3 -B jinxd/build.py /path/to/empty-preview-directory` and open index.html for offline review. Add `--web` for clean routes and versioned assets. Docker overlays the rendered site on the existing public files for jinxd.net and preview-main.jinxd.net. The other hosts use the shared root. The marked provider name uses the same display text as before.

Validate either build with `python3 -B tools/check_site.py /path/to/preview-directory`. Run its tests with `python3 -B -m unittest discover tools`. The stricter optional nav coverage mode is for sites with a complete sitemap in the navigation. This site also has direct links and compatibility routes.

## Screenshot sources

All new screen captures use a dedicated iPhone 17 Pro simulator with no personal account. Screens are cropped at their original aspect ratios. The 440 and 800 pixel WebP variants are listed in screens.json. CSS draws the outer borders on the home page.

- ContainEye 207 supplied setup and host from the initial wizard. The existing project captures Code-Tab.png and Servers-Detail.png supplied tests and processes. The crop excludes the host and process names.
- Recipes 269 supplied add, share and join. A local simulator harness presented the existing AddNewTab, SharingMenuSheet and InvitationView with example data. No invitation or public recipe was created. Toast and shopping are crops of screenshots two and five in the [US listing](https://apps.apple.com/us/app/id6745904570).
- The Podcatcher 266 supplied controls, player, words, library, playback, clip and settings. These are native UI test fixtures with a bundled silent file. The build 267 changes to inserted audio descriptions and playback startup do not affect the controls shown. The install history links to the current registered-device page.
- The retired prediction app uses the project's final-real English iPhone captures 02-create and 04-settle. The Superghost icon is resized from Public/images/superghost.
