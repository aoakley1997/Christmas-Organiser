# Firebase setup — Christmas Together V3.4

The public GitHub Pages directory remains accessible without sign-in. Private votes, availability, profiles, suggestions and outings require Firebase Authentication and Firestore membership. Do not store secrets or passwords in GitHub.

1. Open https://console.firebase.google.com/ and create a project (Christmas Together).
2. Register a Web app in Project settings. Copy the firebaseConfig object, not an Admin SDK service account.
3. In Authentication > Sign-in method enable Email/Password. In Authentication > Settings > Authorized domains add aoakley1997.github.io.
4. Create a Cloud Firestore database in production mode. Choose an Australian region if available (location cannot later be changed).
5. Open Firestore > Rules, paste the entire repository firestore.rules file and publish. Do not use open test-mode rules.
6. In Authentication > Users > Add user create each account. The app converts the sign-in name to lowercase, replaces runs of non-ASCII letters/digits with a dot, trims leading/trailing dots, then appends @christmas.invalid. Example: Jane Smith becomes jane.smith@christmas.invalid. Use distinct names and strong unique passwords (at least 12 characters recommended; the form calls this a private PIN). Synthetic addresses cannot receive password-reset email; the project administrator must manage recovery.
7. Copy each Authentication UID. In Firestore Data create collection groups, document brisbane-2026, subcollection members, document ID equal to the exact UID. Set name (string) to display name and role (string) to admin for the organiser only or member for everyone else. Do not put passwords in Firestore.
8. Edit config.js in GitHub: replace null with the copied web firebaseConfig object, preserve export const groupId = 'brisbane-2026'; and commit. Firebase web config is public client configuration, not a service-account credential.
9. After GitHub Pages publishes, sign in as organiser and a second member in separate browser profiles. Verify cross-device voting, availability, RSVPs, member permissions and unauthenticated access denial. Verify a member cannot edit another member's responses or create plans. Until tested, this is a development release.
10. Existing preview votes are local only and do not migrate automatically. For account removal, remove the membership document and disable/delete the Auth account; existing historical responses may remain.

The organiser can manage event overrides and plans in the app. Membership provisioning is intentionally restricted to Firebase Console. Never share passwords, service account JSON or private keys in GitHub or chat.
