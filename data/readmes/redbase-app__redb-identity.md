# redb.Identity

> **A transport-agnostic OAuth 2.1 / OpenID Connect server for the redb ecosystem.**
> Built on [OpenIddict](https://documentation.openiddict.com/) and [redb.Route](https://github.com/redbase-app/redb-route). Every endpoint is a `direct-vm://` route — call it over HTTP, gRPC, RabbitMQ, SignalR, or **straight from another in-process module with zero network overhead**. Ships as `.tpkg` packages for [redb.Tsak](https://github.com/redbase-app/redb-tsak). REDB-backed, cluster-ready, standards-compliant.

Documentation and articles: <https://redbase.app>

[![License: Apache 2.0](https://img.shields.io/badge/license-Apache_2.0-blue)](https://github.com/redbase-app/redb-identity/blob/main/LICENSE)
[![Website](https://img.shields.io/badge/docs-redbase.app-orange)](https://redbase.app)
[![.NET](https://img.shields.io/badge/.NET-10%20%7C%2011-purple)](https://dotnet.microsoft.com)
[![Providers](https://img.shields.io/badge/storage-PostgreSQL%20%7C%20MSSQL%20%7C%20SQLite-336791)](#provider-matrix-zero-code-changes-between-rows)
[![NuGet: redb.Identity.Core](https://img.shields.io/nuget/v/redb.Identity.Core?label=nuget%3A%20Core&color=004880)](https://www.nuget.org/packages/redb.Identity.Core)
[![NuGet: redb.Identity.Http](https://img.shields.io/nuget/v/redb.Identity.Http?label=nuget%3A%20Http&color=004880)](https://www.nuget.org/packages/redb.Identity.Http)
[![NuGet: redb.Identity.Client](https://img.shields.io/nuget/v/redb.Identity.Client?label=nuget%3A%20Client&color=004880)](https://www.nuget.org/packages/redb.Identity.Client)
[![OIDC](https://img.shields.io/badge/OpenID_Connect-Core_1.0-1F4E79)](#openid-connect)
[![OAuth](https://img.shields.io/badge/OAuth-2.1_%2B_RFC_6749-4A148C)](#oauth-2x-core)
[![DPoP](https://img.shields.io/badge/DPoP-RFC_9449-1565C0)](#oauth-2x-core)
[![PAR](https://img.shields.io/badge/PAR-RFC_9126-1565C0)](#oauth-2x-core)
[![JAR](https://img.shields.io/badge/JAR-RFC_9101-1565C0)](#oauth-2x-core)
[![DCR](https://img.shields.io/badge/DCR-RFC_7591%2F7592-1565C0)](#oauth-2x-core)
[![SCIM](https://img.shields.io/badge/SCIM-2.0_(RFC_7643%2F7644)-2E7D32)](#scim-20-rfc-7643--7644)
[![FIDO2](https://img.shields.io/badge/FIDO2-WebAuthn_L2-006064)](#mfa)
[![Engine](https://img.shields.io/badge/engine-OpenIddict-512BD4)](#)
[![Runtime](https://img.shields.io/badge/runtime-redb.Route-FF6F00)](#)

---

## Contents

- [TL;DR](#tldr) · [Install](#install) · [Quick start](#quick-start) · [What's new in 4.4](#whats-new-in-44)
- [Why redb.Identity exists](#why-redbidentity-exists) · [In-process direct-vm calls](#the-killer-feature-in-process-direct-vm-calls) · [Architecture](#architecture) · [Project structure](#project-structure)
- [Endpoint catalogue](#endpoint-catalogue) · [Standards compliance](#standards-compliance) · [Storage model](#storage-model--built-on-the-redb-object-engine)
- [Cluster-readiness](#cluster-readiness) · [Observability](#observability) · [Security highlights](#security-highlights) · [Audit event catalogue](#audit-event-catalogue)
- [Runnable demos](#runnable-demos-demos) · [Typed SDK](#typed-sdk-iidentityclient) · [Reference BFF](#reference-bff--admin-ui-redbidentityweb) · [Testing](#testing) · [Roadmap](#roadmap-excerpt)

Further documents: [DEPLOYMENT.md](DEPLOYMENT.md) (images, archives, ports, secrets), [HTTPS.md](HTTPS.md) (TLS),
[UPGRADING.md](UPGRADING.md) (what to change per version), [CHANGELOG.md](CHANGELOG.md),
[OPENID_CERTIFICATION.md](OPENID_CERTIFICATION.md), [SECURITY.md](SECURITY.md), [CONTRIBUTING.md](CONTRIBUTING.md).

---

## TL;DR

| If you want… | redb.Identity gives you… |
|---|---|
| A full OIDC / OAuth 2.1 server without ASP.NET coupling | A `direct-vm://`-only core: `token`, `authorize`, `userinfo`, `introspect`, `revoke`, `jwks`, `.well-known/openid-configuration`, PAR, JAR (signed request objects), Device Code, Dynamic Registration. |
| To call Identity from another in-process module **with no HTTP** | `To("direct-vm://identity-token")` from your own `RouteBu

[...截断...]

ilder`. Zero serialization, zero loopback, zero TLS handshake, same exchange. |
| HTTP / gRPC / RabbitMQ / SignalR endpoints | Drop in the matching facade `.tpkg`. Each facade is a thin transport bridge — no business logic. |
| A drop-in user / group / scope / client / consent / audit / session store | Built-in storage via [redb.Core](https://github.com/redbase-app/redb) typed `*Props` objects. Code-first schemes, no migrations. |
| Multi-instance / cluster deployment | DataProtection key-ring + signing keys shared through redb object store. Cleanup timers run leader-only via `.Cluster(true)`. |
| Modern MFA | TOTP (RFC 6238) + SMS/Email OTP + WebAuthn (FIDO2) + Recovery codes. E-mail codes go out through the SMTP channel (`Smtp.Enabled`) or the host's own e-mail channel; SMS OTP needs a delivery channel registered by the host, and none ships. |
| Self-service for end users | `/me/profile`, `/me/sessions`, `/me/mfa`, `/me/webauthn`, `/me/consents`, `/me/federated`. |
| Federation | OIDC / GitHub external providers, stored as redb props objects, admin CRUD. |
| Backchannel logout that works across replicas | RFC 8417-style revoked-SID list (`/revoked-sids/add` + `/since`) + push-and-poll fallback. |
| SCIM 2.0 provisioning | Users + Groups + Bulk endpoints (RFC 7644). |
| RFC compliance | OIDC Core, OAuth 2.1, RFC 7662 (Introspection), RFC 7591/7592 (DCR), RFC 8628 (Device Code), RFC 9126 (PAR), **RFC 9101 (JAR — JWT-Secured Authorization Request, opt-in)**, RFC 9068 (JWT access-token profile — `at+jwt`, full claim set, `aud` issued and verified), RFC 8707 (Resource Indicators), RFC 8693 (Token Exchange, opt-in), RFC 9449 (DPoP), RFC 8417 / OIDC Backchannel Logout. |
| Conformance you can check | Exercised against the **official OpenID Foundation conformance suite** (Config OP, Basic OP). Unsigned `alg:none` request objects are refused, as FAPI 2.0 requires. Per-module results: [OPENID_CERTIFICATION.md](OPENID_CERTIFICATION.md). |

## Install

### NuGet packages

Add the pieces you need; the storage provider is chosen by the host:

```pwsh
# Core OIDC / OAuth 2.1 engine (OpenIddict on redb.Route) + a storage provider
dotnet add package redb.Identity.Core
dotnet add package redb.Postgres.Pro      # or redb.MSSql.Pro / redb.SQLite.Pro

# HTTP facade (OIDC + management + SCIM endpoints)
dotnet add package redb.Identity.Http

# Typed client SDK (IIdentityClient) — for BFFs / services calling Identity
dotnet add package redb.Identity.Client
```

| Package | Purpose |
|---|---|
| [`redb.Identity.Core`](https://www.nuget.org/packages/redb.Identity.Core) | OAuth 2.1 / OIDC engine — OpenIddict pipeline, redb stores, MFA, WebAuthn, federation, signing keys |
| [`redb.Identity.Http`](https://www.nuget.org/packages/redb.Identity.Http) | HTTP / HTTPS facade — discovery, token, authorize, userinfo, introspect, JWKS, PAR, DCR, SCIM, `/me`, management |
| [`redb.Identity.Grpc`](https://www.nuget.org/packages/redb.Identity.Grpc) | gRPC facade — service-to-service surface (token, introspect, revoke, userinfo, discovery, JWKS) + the management services; `.proto` contracts ship in `redb.Identity.Contracts` under `Protos/` |
| [`redb.Identity.Soap`](https://www.nuget.org/packages/redb.Identity.Soap) | WS-Trust facade — `Issue`, `Validate`, `Cancel`, `Renew` over SOAP on the same core routes; WSDL published on GET; TLS required, and its absence is a refusal to start |
| [`redb.Identity.Management`](https://www.nuget.org/packages/redb.Identity.Management) | Transport-neutral management + self-service controllers — thin adapters over `direct-vm://identity-manage-*`, shared by every facade |
| [`redb.Identity.Contracts`](https://www.nuget.org/packages/redb.Identity.Contracts) | Wire DTOs + route-name constants (shared by Core, Http, Client) |
| [`redb.Identity.Client`](https://www.nuget.org/packages/redb.Identity.Client) | Typed HTTP SDK (`IIdentityClient`) + backchannel OIDC client |
| [`redb.Identity.DataProtection`](https://www.nuget.org/packages/re