# Data protection release

Production rules remain unchanged until reviewed and tested. Proposed rules deny client deletes for events, plans and suggestions while retaining intentional own-vote removal. Firebase console and privileged Admin SDK operations bypass these rules.

Before release: back up Firestore and separately protect Authentication accounts; record current deployed rules and website commit; use a separate Firebase project or emulator with synthetic records; test sign-in, vote toggle, availability, suggestions, plan editing and denied deletes. Preserve event IDs, profile IDs and document paths. Never use production for destructive testing.

Rollback: restore the previous website entrypoint and rules if needed. Website rollback does not restore data. Test recovery in a separate database before any production restoration. Managed backups may require billing. Do not publish private exports to GitHub.
