# Christmas Together — V2 development preview

This repository now includes index.html, app.js, events.json, config.js and firestore.rules. Preview with GitHub Pages or run python3 -m http.server 8000 locally. The preview is not a production release.

## Current limitations
The provisional directory contains 15 listings, not the full V1 or planned V2 directory. Dates, prices, links and venues require organiser confirmation. Category artwork replaces photographs. The map shows a selected venue. Browser and live Firebase tests have not been run. Demo sign-in is local only and grants demo organiser privileges; never enter real credentials or private data in demo mode. Suggestions can be marked reviewed; full event editing and approval-to-publication are not implemented.

## Firebase
Create a separate Firebase project, register a web app and replace null in config.js with its web configuration. Enable email/password authentication and create Firestore. Publish firestore.rules. Provision accounts manually with unique name aliases (lowercase, non-alphanumeric sequences replaced by dots, @christmas.invalid) and strong unique passwords. Add groups/brisbane-2026/members/{UID} documents with name and role (admin for sole organiser, member for others). Never commit passwords or service account keys. Test permissions and live workflows before sharing. 

## GitHub Pages
Settings > Pages > Deploy from a branch > main / root. The expected URL is https://aoakley1997.github.io/Christmas-Organiser/. Deployment has not been verified.

## Next steps
Restore and audit the full event directory, verify social listings, source licensed photos, implement full event administration, test Firebase rules and browser workflows, then release.
