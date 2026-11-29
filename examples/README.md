# Examples

- `valid/<schema>[.<variant>].json` must validate against `schemas/<schema>.schema.json`.
- `invalid/<schema>.<reason>.json` must **fail** validation; the file name says why.

All data is fictional: parties use `.example` domains, people do not exist, and hashed identifiers are hashes of
sample addresses such as `asha.sample@example.com`.

## About the signatures

Signatures in these examples (for example in `valid/completion-receipt.json`) were made with the **published RFC 8037
Appendix A Ed25519 test key** (`kid: rfc8037-test-key`). That key's private part is public in the RFC, so these
signatures prove nothing. Never use the key outside tests. Generate your own keys with the SDKs
(`generate_jwk` / `generateJwk`) and keep private keys out of git.
