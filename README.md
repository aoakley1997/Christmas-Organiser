# Christmas Together — Brisbane 2026 (development build)

> **Repository setup in progress.** This repository currently contains the HTML entry point, Firebase configuration placeholder, Firestore rules, and documentation. The application will **not run until `app.js` and `events.json` have been uploaded** from the V1 package. Do not enable GitHub Pages or share with guests as a working site yet. No production Firebase or multi-user security testing has been performed.


## Preview
Run `python3 -m http.server 8000` in this folder and open http://localhost:8000. Demo uses browser storage, any name and PIN of 6+ characters, and grants demo admin rights. No shared data in demo. Do not use demo for real private information.

## Firebase (real shared mode)
1. Create a new Firebase project at https://console.firebase.google.com/. Add a Web app and copy its configuration object into config.js instead of null. Do not add service account secrets.
2. Enable Authentication > Sign-in method > Email/password. Create Firestore in production mode. Paste firestore.rules into Firestore Rules and publish.
3. Provision users manually via Authentication > Users > Add user. The app maps display names to lowercase ASCII aliases: e.g. Alex Smith becomes alex.smith@christmas.invalid (punctuation and spaces collapse to dots). Use unique names, strong randomly generated private PINs (prefer 10+ characters; Firebase treats them as passwords). No email recovery for these aliases; organiser resets credentials manually. Never store PINs in Firestore. Avoid name collisions.
4. Copy each Authentication UID. In Firestore create collection groups, document brisbane-2026, subcollection members, document matching UID. Add string fields name (display name) and role (admin for sole organiser, member for everyone else). No client can grant roles. Account creation alone does not grant membership. Remove membership and disable auth to revoke access. Group data is visible to all admitted members except individual budgets. Public seed events are intentionally public.
5. In Authentication settings add your GitHub Pages hostname to authorized domains if needed. Test two separate member accounts and one admin account before sharing. Confirm members cannot edit events/plans or other users' votes/budgets. Verify live updates. No live Firebase tests were run in this delivery.

## GitHub Pages
Create a new GitHub repository, upload index.html, app.js, config.js, events.json, firestore.rules and this README to its root. Settings > Pages > Deploy from a branch > main / root. Open the generated URL after deployment. Firebase client configuration is public by design; security depends on Auth and Rules. Do not commit passwords or service credentials. Share link and individual credentials privately. HTTPS hosting serves modules correctly.

## Directory notes
38 source-checked listings from Brisbane, South Bank, Ipswich and Moreton Bay; official sources checked 1 Dec 2026. Enchanted Garden is already running; date ranges are clipped to December. South Bank market hours conflict between official listings; check the organiser. Unknown prices are blank, not assumed free. No live ticket availability checks beyond council's sold-out notice. Logan is not yet covered. Add further verified listings via admin. Photo fields accept HTTPS URLs for images you have permission to use; decorative category artwork is provided until licensed photos are added. The map selects one event venue, not a multi-pin map. Calendar exports individual confirmed outings as ICS without end time. Annual reuse requires changing seed dates, calendar month/year, group ID and heading. No automated year rollover.

## Checks after setup
Sign in as each role; vote and refresh on two devices; select dates; submit a suggestion and approve; add/edit/delete event; confirm and cancel plan; RSVP; open ICS; test map and budget; verify Firestore access with nonmembers. Source URLs and ticket prices should be rechecked before visits. This is a development build, not a security-audited production service.