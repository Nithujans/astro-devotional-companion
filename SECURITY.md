# Security reporting and development

Report a suspected vulnerability privately to the repository owner using an established private channel. Include the affected component, revision, observed impact and a sanitized description. Keep credentials, birth details and source scans out of issues, logs and test fixtures. If a secret is exposed, notify its owner privately and rotate it before cleanup.

Development services bind to loopback. Keep local settings in the ignored .env file. Production access, hosting and data residency need separate approval under D-15. The detailed security and privacy design is tracked under S0-11.
