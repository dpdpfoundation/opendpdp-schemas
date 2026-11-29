# OpenDPDP JSON Schemas

Normative JSON Schemas (draft 2020-12) for the OpenDPDP v0.1 data model and protocol messages, with valid and invalid
examples and a validation script.

Status: **v0.1 draft**. Schema `$id`s use `https://dpdpfoundation.org/schemas/opendpdp/0.1/` (planned; not yet
hosted, so tools must resolve them locally, as `scripts/validate.py` does).

## Contents

| Group | Schemas (`schemas/*.schema.json`) |
|---|---|
| Shared definitions | `common` (ids, party ids, timestamps with offset, identities, statuses, denial reasons, results, cascade entries) |
| Data model (spec chapter 3) | `principal-record`, `notice-record`, `consent-artefact`, `purpose`, `processing-record`, `processor-entry`, `rights-request`, `grievance`, `breach-notification`, `audit-event`, `completion-receipt` |
| DRPP (spec chapter 8) | `drpp-request`, `drpp-status`, `status-callback`, `discovery`, `error` |
| Consent-manager interface (spec chapter 4) | `cm-consent-request`, `cm-notification` |

Rules that are hard to see in a table but enforced here include:

- a `legal_retention` result needs `citation` and `retain_until`;
- a nominee or guardian rights request needs `L3_guardian_or_nominee` verification;
- type-specific DRPP fields (`payload`, `scope.purposes` + `then`, `retention`, `hold_ref`);
- timestamps must carry an explicit UTC offset.

`examples/valid/` has 22 examples that must pass; `examples/invalid/` has 18 that must fail, each named
`<schema>.<what-is-wrong>.json`. See [examples/README.md](examples/README.md).

## Quickstart

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt
python scripts/validate.py
```

Expected output ends with `PASS`. CI runs the same script on every push and pull request.

To validate your own document, load all files in `schemas/` into a `referencing.Registry` (they reference each other
by relative `$ref`, e.g. `common.schema.json#/$defs/id`) and validate against the schema you need. The SDKs and the
conformance suite do this for you.

## Keeping things in sync

The OpenAPI repo and the conformance suite carry copies of these schemas. When you change a schema here, open matching
pull requests there (each has a sync script or instructions).

## Licence

Apache-2.0 (see [LICENSE](LICENSE) and [NOTICE](NOTICE)). Contributions: [CONTRIBUTING.md](CONTRIBUTING.md).

## Related repositories

All under [github.com/dpdpfoundation](https://github.com/dpdpfoundation) (planned organisation):

| Repo | What it holds |
|---|---|
| [opendpdp-spec](https://github.com/dpdpfoundation/opendpdp-spec) | The OpenDPDP specification (Markdown, CC BY 4.0) |
| [opendpdp-schemas](https://github.com/dpdpfoundation/opendpdp-schemas) | JSON Schemas 2020-12 and examples |
| [opendpdp-openapi](https://github.com/dpdpfoundation/opendpdp-openapi) | OpenAPI 3.1 definition of DRPP and the consent-manager interface |
| [opendpdp-sdk-js](https://github.com/dpdpfoundation/opendpdp-sdk-js) | TypeScript / JavaScript SDK |
| [opendpdp-sdk-python](https://github.com/dpdpfoundation/opendpdp-sdk-python) | Python SDK |
| [opendpdp-receiver](https://github.com/dpdpfoundation/opendpdp-receiver) | Reference processor-side receiver (FastAPI) |
| [opendpdp-conformance](https://github.com/dpdpfoundation/opendpdp-conformance) | Conformance tests T01–T14 |
| [opendpdp-dpa-clauses](https://github.com/dpdpfoundation/opendpdp-dpa-clauses) | 12-clause processor contract pack (CC BY 4.0) |
| [.github](https://github.com/dpdpfoundation/.github) | Organisation profile, contributing guide, code of conduct, governance |

Website: [dpdpfoundation.org](https://dpdpfoundation.org) (planned).

## Status and disclaimer

**v0.1 draft.** OpenDPDP is initiated and authored by TruePrivacy / NamLabs and stewarded by the proposed DPDP
Foundation as a vendor-neutral open standard. It is not endorsed by MeitY or the Data Protection Board of India.
Field names, endpoints and default deadlines are proposals; the DPDP Act 2023 and DPDP Rules 2025 prescribe no
technical format. Nothing here is legal advice.
