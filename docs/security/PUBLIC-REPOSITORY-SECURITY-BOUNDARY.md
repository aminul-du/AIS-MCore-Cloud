# Public repository security boundary

This repository is public. Treat every committed file and all Git history as publicly readable.

Never commit credentials, access tokens, private keys, customer data, internal host inventories, sensitive IP allocations, private tunnel identifiers/secrets, production configuration or unredacted incident data. Use synthetic examples and environment-based local configuration. Review generated archives and history, not only the latest diff. Run secret scanning before each release.

The initial scaffold does not include a completed history-wide secret scan, formal public-exposure review or penetration test. Do not claim these are complete. If sensitive data is discovered, rotate/revoke affected credentials first, then follow incident response; deleting a file alone does not remove Git history exposure.
