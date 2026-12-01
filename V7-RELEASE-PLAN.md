# V7 development and release gates

Production entrypoint remains unchanged. V6.3 candidate must be tested against an emulator or separate Firebase project before deployment. Never point a preview at production.

## Additive V7 schema
- dayAvailability: profile/date status; no change to existing event availability.
- comments: event/profile/text/createdAt, append-only with moderation flag.
- outings: separate multi-event itinerary referencing existing event and plan IDs.
- activity: append-only records, no private invitation secrets.
- booking reminders: optional fields on existing plans, preserve all existing fields.
- offline: public event directory only by default; do not cache private family data on shared devices.
- organiser: archive/restore, export, backup status, profile controls with stable IDs.

## Required gates
1. Backup Firestore and Authentication separately; verify restore in test environment.
2. Test rules for unauthenticated, family, organiser and cross-profile access; deny permanent deletes except own vote toggle.
3. Test existing records and ID compatibility, sign-in, vote/undo, availability, comments, itinerary, booking, suggestions and offline.
4. Test mobile Safari, iPad and desktop; compare actual screenshots to design.
5. Verify image relevance and broken links. Preserve existing photos and event IDs.
6. Explicit production approval after test evidence; rollback entrypoint and rules independently.
