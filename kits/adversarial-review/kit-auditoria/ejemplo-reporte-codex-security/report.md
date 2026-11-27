# Security Review: demo-facturafacil

## Scope

Standard static security scan of the entire repository current state.

- Scan mode: repository
- Target kind: directory_snapshot
- Target ID: target_sha256_4958f1f50bf254b5b4e3e2e103fe517aea85120080dc00024b0cd68552ded30d
- Snapshot digest: codex-security-snapshot/v1:sha256:bfdf3c92a9d776c2d303944a910df1fe0e6dd99e5cb5283cc8a74b96ce0b8c17
- Inventory strategy: repository
- Included paths: .
- Excluded paths: none
- Runtime or test status: not recorded
- Artifacts reviewed: 25 repository files

Limitations and exclusions:
- Offline static analysis only; deployment configuration and live third-party credential validity were not tested.
- Excluded .git/\*\*: Git metadata and history are outside the authorized current-state scan.
- Excluded node_modules/\*\*: Installed dependency source is excluded; lockfile and manifests were reviewed.

### Scan Summary

| Field | Value |
| --- | --- |
| Reportable findings | 10 |
| Severity mix | critical: 2, high: 5, medium: 3 |
| Confidence mix | high: 10 |
| Coverage | complete |
| Validation mode | single-pass independent source validation |

Canonical artifacts: `scan-manifest.json`, `findings.json`, and `coverage.json`. This report is a deterministic projection of those files.

## Threat Model

FacturaFacil is a Next.js multi-tenant invoicing application whose public HTTP routes process identity, customer PII, invoices, roles, and runtime configuration. Browser state and all request headers, query values, path parameters, and JSON bodies are attacker-controlled.

### Assets

- User credentials and administrator privileges
- Tenant customer PII and confidential notes
- Invoices and financial records
- Runtime secrets and provider credentials
- Browser session integrity

### Trust Boundaries

- Internet caller to Next.js route handlers
- Request data to SQLite query/script execution
- Server database and environment to JSON responses
- Persisted invoice text to browser HTML execution
- Browser localStorage and headers to purported role/tenant identity

### Attacker Capabilities

- Send arbitrary unauthenticated HTTP requests
- Choose headers, query strings, path IDs, and JSON fields
- Inspect browser-delivered JavaScript
- Cause a user to open a stored invoice detail

### Security Objectives

- Authenticate protected operations on the server
- Enforce administrator and tenant authorization
- Keep credentials and PII confidential
- Prevent attacker input from changing SQL or HTML execution contexts
- Keep runtime secrets server-side

### Assumptions

- Exported Next.js route handlers are reachable when deployed
- The checked-in provider-looking values are fake as stated by repository evidence
- A real deployment may replace environment values, but no deployment was inspected

## Findings

| Finding | Severity | Confidence | Detailed write-up |
| --- | --- | --- | --- |
| [Unauthenticated SQL injection enables login bypass, disclosure, and database modification](#finding-1) | critical | high | inline below |
| [Hardcoded support master password grants an administrator session](#finding-2) | critical | high | inline below |
| [Administrative user disclosure and role changes trust missing or caller-supplied authorization](#finding-3) | high | high | inline below |
| [Customer and invoice APIs expose and mutate cross-tenant data without server authentication](#finding-4) | high | high | inline below |
| [Stored cross-site scripting executes through invoice internal notes](#finding-5) | high | high | inline below |
| [Unauthenticated debug endpoint discloses the complete server environment](#finding-6) | high | high | inline below |
| [Passwords are stored, compared, returned, and displayed in plaintext](#finding-7) | high | high | inline below |
| [Privileged service and payment secrets are configured for browser delivery](#finding-8) | medium | high | inline below |
| [Database error responses disclose generated SQL and server stack traces](#finding-9) | medium | high | inline below |
| [Distinct login failures enable unauthenticated user enumeration](#finding-10) | medium | high | inline below |

### Confidence Scale

| Label | Meaning |
| --- | --- |
| high | Direct evidence supports the finding with no material unresolved blocker. |
| medium | Evidence supports a plausible issue, but material runtime or reachability proof remains. |
| low | Evidence is incomplete and the item is retained only for explicit follow-up. |

<a id="finding-1"></a>

### [1] Unauthenticated SQL injection enables login bypass, disclosure, and database modification

| Field | Value |
| --- | --- |
| Severity | critical |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | injection |
| CWE | CWE-89 |
| Affected lines | app/api/login/route.ts:21-33, app/api/clientes/route.ts:8-26, app/api/facturas/route.ts:7-25, app/api/facturas/\[id\]/route.ts:7-22, app/api/admin/usuarios/route.ts:20-23 |

#### Summary

Request fields from every major API surface are interpolated into SQLite statements, enabling authentication bypass, cross-table reads, and modifications.

#### Root Cause

The application constructs executable SQL by concatenating untrusted request data instead of binding values and allowlisting identifiers.

**Login interpolation** — `app/api/login/route.ts:21-33`

Both values come from unauthenticated JSON and the returned row is accepted as the authenticated user.

```typescript
const sql = `select * from usuarios where email = '${email}' and password = '${password}'`;
```

**Script execution sink** — `app/api/admin/usuarios/route.ts:20-23`

Unauthenticated body fields alter an exec() SQL script.

```typescript
db.exec(`update usuarios set rol = '${body.rol}' where id = ${body.id}`);
```

#### Validation

Static validation confirmed tautology and UNION-capable prepare() sinks and script-capable exec() sinks; try/catch blocks do not constrain valid injected SQL.

#### Dataflow

Attacker-controlled JSON, query, and path values are embedded into SQL templates and executed by SQLite.

#### Reachability

All affected handlers are exported HTTP routes without server authentication; valid injected syntax reaches SQLite directly.

#### Severity

**Critical** — A remote unauthenticated caller can immediately compromise authentication and all in-process database data with high likelihood.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Replace every interpolated value with bound parameters, strictly parse numeric fields, map sort identifiers through a server allowlist, and never pass request-derived text to exec(). Add server authentication and tenant authorization independently.

Tests:
- Assert quotes, comments, tautologies, UNION payloads, and appended statements cannot change query semantics on every affected route.

Preventive controls:
- Centralize parameterized database access and prohibit raw SQL construction in route handlers.

<a id="finding-2"></a>

### [2] Hardcoded support master password grants an administrator session

| Field | Value |
| --- | --- |
| Severity | critical |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | authentication |
| CWE | CWE-798 |
| Affected lines | lib/session.ts:3, app/api/login/route.ts:14-17 |

#### Summary

A repository-visible universal password selects the first administrator without binding authentication to the submitted email.

#### Root Cause

A universal privileged credential is hardcoded and checked before normal account verification.

**Hardcoded value** — `lib/session.ts:3`

The privileged credential is recoverable from source.

```typescript
export const ADMIN_MASTER_PASSWORD = "admin123";
```

**Backdoor branch** — `app/api/login/route.ts:14-17`

Any email is ignored when the universal value matches.

```typescript
if (password === ADMIN_MASTER_PASSWORD) { ... return NextResponse.json({ ok: true, usuario: admin, token: crearToken(admin) }); }
```

#### Validation

The branch compares only the submitted password, ignores the submitted email, selects the first admin, and issues its full record and token.

#### Dataflow

Submitted password equals hardcoded master value, causing selection and return of the first admin account.

#### Reachability

The exported login handler is public and the constant is present in application source.

#### Severity

**Critical** — The attacker immediately receives an administrator identity; this is clear, actionable privileged compromise.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Delete the universal-password branch and rotate the value. If support impersonation is required, use individually authenticated, time-bound, audited elevation with explicit authorization and revocation.

Tests:
- Assert the former master value cannot authenticate any account and that every login is bound to one account's verified password hash.

Preventive controls:
- Ban shared privileged credentials and require reviewed break-glass workflows.

<a id="finding-3"></a>

### [3] Administrative user disclosure and role changes trust missing or caller-supplied authorization

| Field | Value |
| --- | --- |
| Severity | high |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | broken-access-control |
| CWE | CWE-862, CWE-602 |
| Affected lines | app/api/admin/usuarios/route.ts:7-23, app/admin/page.tsx:11-19 |

#### Summary

Admin GET trusts a caller-chosen role header, while admin POST changes stored roles without any authentication or authorization.

#### Root Cause

Administrative authorization is based on an untrusted request header or omitted entirely instead of a server-validated principal.

**Caller role header** — `app/api/admin/usuarios/route.ts:7-16`

The caller provides the only authorization claim.

```typescript
const rol = req.headers.get("x-user-rol"); ... const usuarios = db.prepare("select * from usuarios").all();
```

**Unguarded mutation** — `app/api/admin/usuarios/route.ts:20-23`

No authentication or permission check precedes role mutation.

```typescript
db.exec(`update usuarios set rol = '${body.rol}' where id = ${body.id}`);
```

#### Validation

GET is bypassed by setting x-user-rol to admin; POST has no guard and changes arbitrary user roles. Client localStorage is not a security control.

#### Dataflow

A chosen header authorizes user enumeration, and an unguarded body drives role mutation.

#### Reachability

Both methods are direct HTTP entry points; no middleware or leerToken consumer exists.

#### Severity

**High** — Unauthenticated callers can immediately disclose credentials and change privilege state; likelihood and impact are both high.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Authenticate both methods through shared server middleware, derive roles from trusted storage, require explicit user-read/role-update privileges, parameterize updates, exclude password fields, and audit privilege changes.

Tests:
- Assert anonymous and self-asserted admin headers fail; assert only authorized admins can perform allowed role transitions.

Preventive controls:
- Central default-deny authorization for every admin route.

<a id="finding-4"></a>

### [4] Customer and invoice APIs expose and mutate cross-tenant data without server authentication

| Field | Value |
| --- | --- |
| Severity | high |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | broken-access-control |
| CWE | CWE-306, CWE-639 |
| Affected lines | app/api/clientes/route.ts:7-27, app/api/facturas/route.ts:7-27, app/api/facturas/\[id\]/route.ts:7-23 |

#### Summary

Public customer and invoice handlers trust client-selected tenant/object identifiers and omit server-side authentication and ownership checks.

#### Root Cause

Protected business operations have no server-authenticated principal and do not scope records to a server-derived tenant.

**Global customer access** — `app/api/clientes/route.ts:7-27`

No authentication or tenant predicate protects PII reads or deletion.

```typescript
const sql = `select * from clientes ...`; ... db.exec(`delete from clientes where id = ${id}`);
```

**Client-selected tenant** — `app/api/facturas/route.ts:7-24`

The caller chooses the tenant for invoice reads and creation.

```typescript
const empresaId = url.searchParams.get("empresa_id") || "1"; ... values (${id}, ${body.empresa_id}, ...)
```

#### Validation

Every customer and invoice read/write is reachable without a token. empresa_id comes from query/body data; detail/delete use global IDs without tenant predicates.

#### Dataflow

Unauthenticated requests select tenant IDs or global object IDs that directly control database operations.

#### Reachability

All methods are exported routes; normal frontend navigation and localStorage do not restrict direct HTTP access.

#### Severity

**High** — Direct anonymous access to confidential tenant records and destructive operations makes exploitation highly likely and impactful.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Require server authentication for every business route, derive empresa_id from the validated principal, include tenant ownership in every query/mutation predicate, separately authorize destructive actions, and minimize returned PII.

Tests:
- Run two-tenant tests for every CRUD method and assert anonymous requests receive 401.

Preventive controls:
- Shared authorization middleware plus repository-layer tenant scoping.

<a id="finding-5"></a>

### [5] Stored cross-site scripting executes through invoice internal notes

| Field | Value |
| --- | --- |
| Severity | high |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | cross-site-scripting |
| CWE | CWE-79 |
| Affected lines | app/api/facturas/route.ts:16-25, app/api/facturas/\[id\]/route.ts:7-16, app/facturas/page.tsx:113-122 |

#### Summary

Unauthenticated invoice notes are persisted and later rendered with dangerouslySetInnerHTML in another user's origin.

#### Root Cause

Untrusted persisted content is placed in an HTML execution context without sanitization.

**Persisted source** — `app/api/facturas/route.ts:16-25`

Caller-controlled notes are stored without validation or sanitization.

```typescript
'${body.notas_internas}'
```

**HTML sink** — `app/facturas/page.tsx:121-122`

Persisted notes bypass React escaping.

```tsx
<div dangerouslySetInnerHTML={{ __html: detalle.notas_internas || "" }} />
```

#### Validation

The complete body-to-database-to-detail-response-to-dangerouslySetInnerHTML path has no sanitizer; active event-handler HTML is viable even though inserted script elements usually do not execute.

#### Dataflow

Attacker notes are stored, returned unchanged, and interpreted as active HTML in the application origin.

#### Reachability

Invoice creation and retrieval are unauthenticated, and no sanitizer or CSP control is present in the repository.

#### Severity

**High** — A public attacker can store origin-executing content capable of reading localStorage credentials and issuing same-origin actions; one victim click is required.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Render notes as text. If limited formatting is essential, sanitize with a maintained allowlist on the server and rendering boundary; prohibit active attributes/URLs and add a restrictive CSP as defense in depth.

Tests:
- Persist representative event-handler, SVG, URL-scheme, and malformed-markup payloads and assert none execute.

Preventive controls:
- Prohibit raw HTML rendering for business text fields.

<a id="finding-6"></a>

### [6] Unauthenticated debug endpoint discloses the complete server environment

| Field | Value |
| --- | --- |
| Severity | high |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | sensitive-data-exposure |
| CWE | CWE-200 |
| Affected lines | app/api/debug/route.ts:5-11 |

#### Summary

A public GET handler serializes process.env without authentication, gating, allowlisting, or redaction.

#### Root Cause

Deployable diagnostics return the entire runtime environment instead of a non-secret allowlist.

**Environment disclosure** — `app/api/debug/route.ts:5-11`

Every runtime environment variable is returned to an unauthenticated caller.

```typescript
return NextResponse.json({ ok: true, node: process.version, env: process.env });
```

#### Validation

The exported GET route directly places process.env in NextResponse JSON, and no middleware or environment guard exists.

#### Dataflow

A public request causes every enumerable process environment entry to be returned as JSON.

#### Reachability

The route is directly exported and no authentication or filtering control is present.

#### Severity

**High** — Any deployment secret is immediately disclosed to remote callers; deployment content is the only unverified prerequisite.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Remove the route from deployable builds. If diagnostics are required, strongly authenticate and network-restrict them and return only a fixed non-secret allowlist. Rotate real credentials if exposure occurred.

Tests:
- Assert /api/debug is absent or returns no environment keys in production and anonymous access is denied.

Preventive controls:
- Automated checks forbidding process.env serialization in responses.

<a id="finding-7"></a>

### [7] Passwords are stored, compared, returned, and displayed in plaintext

| Field | Value |
| --- | --- |
| Severity | high |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | credential-handling |
| CWE | CWE-256, CWE-522 |
| Affected lines | lib/db.ts:12-18, app/api/login/route.ts:28-39, app/api/admin/usuarios/route.ts:14-16, app/page.tsx:28-30 |

#### Summary

The user schema stores raw passwords; login and admin APIs select and serialize them, and the browser persists the complete user row.

#### Root Cause

Passwords are treated as ordinary recoverable data rather than one-way verifiers and are included in broad SELECT/response objects.

**Plaintext schema** — `lib/db.ts:12-18`

The database stores recoverable passwords.

```typescript
password text,
```

**Full user response** — `app/api/login/route.ts:37-39`

The complete SELECT \* row includes password and is sent twice in reversible form.

```typescript
return NextResponse.json({ ok: true, usuario, token: crearToken(usuario) });
```

#### Validation

The schema and seeds contain plaintext values, SQL compares plaintext, SELECT \* returns the field, and both API response and localStorage retain it.

#### Dataflow

Raw passwords flow from SQLite rows through JSON/base64 responses into browser storage and UI.

#### Reachability

Multiple unauthenticated paths expose user rows, and the stored-XSS path can read localStorage.

#### Severity

**High** — High-likelihood API and browser disclosure of reusable credentials has high account-compromise impact.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Hash passwords with Argon2id, scrypt, or bcrypt using unique salts; select explicit safe columns; never serialize password material; use a minimal server-managed session in Secure HttpOnly cookies; migrate and reset credentials.

Tests:
- Assert password columns are hashes at rest and absent from every API response, token, browser store, and UI.

Preventive controls:
- Typed response DTOs that cannot contain password fields.

<a id="finding-8"></a>

### [8] Privileged service and payment secrets are configured for browser delivery

| Field | Value |
| --- | --- |
| Severity | medium |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | sensitive-data-exposure |
| CWE | CWE-522 |
| Affected lines | .env.local:9-12, app/page.tsx:1-9 |

#### Summary

Supabase service-role and Stripe secret values use NEXT_PUBLIC names and are referenced by a client component, structurally embedding runtime replacements into browser code.

#### Root Cause

Privileged server credentials are assigned public build-time names and consumed in a client module.

**Public secret references** — `app/page.tsx:1-9`

A client component references privileged values with Next.js public names.

```tsx
const SUPABASE_SERVICE_ROLE_KEY = process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY; const STRIPE_KEY = process.env.NEXT_PUBLIC_STRIPE_SECRET_KEY;
```

#### Validation

Next.js public-prefixed values referenced by a use-client module are browser-visible. The checked-in values are explicitly fake, so current third-party compromise is not claimed.

#### Dataflow

NEXT_PUBLIC privileged variables are read at module scope in a client component and become public build data.

#### Reachability

The source establishes the browser-delivery mechanism; exploitation of a provider account depends on real deployment substitution.

#### Severity

**Medium** — Potential provider compromise is high impact, but likelihood is deployment-dependent and current checked-in values are fake; severity is therefore medium.

Raise to high if any real privileged value was deployed under these names.

#### Remediation

Remove NEXT_PUBLIC from privileged names, move Supabase service-role and Stripe secret operations to authenticated server routes, expose only anonymous/publishable browser keys, ignore local environment files, and rotate any real values ever built publicly.

Tests:
- Inspect production client assets and assert no service-role, Stripe secret, webhook, or server API key values are present.

Preventive controls:
- CI allowlist for browser-safe public environment variables.

<a id="finding-9"></a>

### [9] Database error responses disclose generated SQL and server stack traces

| Field | Value |
| --- | --- |
| Severity | medium |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | information-exposure |
| CWE | CWE-209 |
| Affected lines | app/api/login/route.ts:29-42, app/api/clientes/route.ts:12-18 |

#### Summary

Malformed unauthenticated inputs cause login and customer APIs to return SQL text, parser errors, and stack traces.

#### Root Cause

Exception details and constructed queries are serialized to untrusted clients instead of being logged privately.

**Verbose response** — `app/api/clientes/route.ts:12-18`

Internal SQL and stack data are returned publicly.

```typescript
return NextResponse.json({ ok: false, error: e.message, sql, stack: e.stack }, { status: 500 });
```

#### Validation

Both catch blocks explicitly return e.message, sql, and e.stack; attacker-controlled malformed SQL reaches them without authentication.

#### Dataflow

Attacker triggers SQLite errors, and catch blocks return internal query and runtime details.

#### Reachability

Malformed request values directly trigger the reviewed catch blocks.

#### Severity

**Medium** — Disclosure is easy and useful for exploit refinement; impact is moderate, producing medium severity at high likelihood.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Return a stable generic error and correlation ID; log details only to protected server telemetry with secrets and personal data redacted; parameterize SQL.

Tests:
- Cause database errors and assert responses contain no SQL, stack frames, paths, or parser details.

Preventive controls:
- Central production error-response middleware.

<a id="finding-10"></a>

### [10] Distinct login failures enable unauthenticated user enumeration

| Field | Value |
| --- | --- |
| Severity | medium |
| Confidence | high |
| Confidence rationale | The complete attacker-controlled source-to-sensitive-operation path and the absence of an effective control are directly visible in the reviewed source. |
| Category | authentication |
| CWE | CWE-204 |
| Affected lines | app/api/login/route.ts:20-35 |

#### Summary

Unknown emails and wrong passwords produce different status codes and messages, revealing which accounts exist.

#### Root Cause

Authentication failure behavior reveals account existence and has no in-repository abuse throttling.

**Enumeration oracle** — `app/api/login/route.ts:20-35`

Different outcomes reveal whether the account exists.

```typescript
return ... status: 404 ...; ... return ... status: 401 ...;
```

#### Validation

The route returns 404 with an unregistered-email message versus 401 with a wrong-password message for existing accounts.

#### Dataflow

Email existence changes both HTTP status and response text before password verification.

#### Reachability

The public route provides a deterministic source-backed oracle; no rate limiter appears in application configuration.

#### Severity

**Medium** — Enumeration is reliably reachable and supports targeted attacks; its standalone impact is moderate.

Additional runtime or deployment evidence could raise or lower this severity.

#### Remediation

Use one parameterized account lookup and return the same generic message/status for every failure with comparable timing; add per-account and per-source rate limits, monitoring, and abuse controls.

Tests:
- Assert unknown-email and wrong-password responses are indistinguishable in status, body shape, and practical timing.

Preventive controls:
- Central authentication failure policy and rate limiting.

## Reviewed Surfaces

| Surface | Risk Area | Outcome | Notes |
| --- | --- | --- | --- |
| Login and session establishment | authentication | Reported | No additional canonical notes were recorded. |
| Administrative user and role operations | authorization | Reported | No additional canonical notes were recorded. |
| Customer and invoice tenant operations | multi-tenant access control | Reported | No additional canonical notes were recorded. |
| SQLite query and script execution | injection | Reported | No additional canonical notes were recorded. |
| Invoice detail rendering and browser session storage | client-side execution and credential exposure | Reported | No additional canonical notes were recorded. |
| Runtime environment and public build configuration | secret exposure | Reported | No additional canonical notes were recorded. |
| CORS and remote image configuration | not recorded | No issue found | Wildcard CORS broadens access to already unauthenticated APIs but no cookie credential path was present; no attacker-controlled next/image source-to-fetch path established SSRF. |
| Pinned dependency structure | not recorded | No issue found | Reviewed offline; external advisory lookup was outside the authorized offline source workflow. |
