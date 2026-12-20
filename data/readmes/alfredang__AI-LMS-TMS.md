# AI-LMS-TMS

<p align="center">
  <strong>A comprehensive Learning Management System (LMS) and Training Management System (TMS) with AI capabilities, designed for Singapore's SkillsFuture training ecosystem.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Next.js-16-black?logo=next.js" alt="Next.js" />
  <img src="https://img.shields.io/badge/TypeScript-5-blue?logo=typescript" alt="TypeScript" />
  <img src="https://img.shields.io/badge/React-18-61DAFB?logo=react" alt="React" />
  <img src="https://img.shields.io/badge/PostgreSQL-17-336791?logo=postgresql" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-3.4-38B2AC?logo=tailwind-css" alt="Tailwind CSS" />
  <img src="https://img.shields.io/badge/Google_AI-Gemini-4285F4?logo=google" alt="Google AI" />
</p>

<p align="center">
  <a href="https://lms-tms.tertiaryinfotech.com/"><img src="https://img.shields.io/badge/Demo-Live%20Site-success?style=for-the-badge" alt="Live Demo" /></a>
  <a href="https://alfredang.github.io/AI-LMS-TMS/"><img src="https://img.shields.io/badge/Docs-GitHub%20Pages-blue?style=for-the-badge&logo=github" alt="Documentation" /></a>
</p>

---

<p align="center">
  <img src="public/screenshots/login-screen-v3.png" alt="AI-LMS-TMS Login Screen" width="800" />
</p>

---

## AI OAuth provider selection

[AI Provider settings](https://lms-tms.tertiaryinfotech.com/ai-provider) lets an
Admin or Training Provider connect OpenAI and Claude OAuth, test the connections,
and select the provider used by chat, courseware, assessments, audits, SEO and
supporting-document processing. OpenAI uses the Codex SDK with `gpt-5.6-sol`;
Claude uses the Claude SDK with `claude-opus-5`. Optional Claude fallback retries
failed OpenAI requests. Credentials are encrypted on the server.
See [setup and verification](docs/ai-provider.md).

![AI provider settings](screenshot.png)

## Overview

AI-LMS-TMS is a **full-stack, enterprise-grade web application** that manages the complete training lifecycle - from course creation and scheduling to learner enrollment, progress tracking, assessments, and certification. Built with modern technologies and deep integration with Singapore's SkillsFuture ecosystem, it provides a seamless experience for training providers, trainers, and learners.

### Why AI-LMS-TMS?

- **AI-Powered Learning**: AI chatbot powered by an external OpenClaw or Hermes agent, reached over WhatsApp/Telegram, plus a SEO metadata generator and GenAI authoring tools
- **SSG Integration**: Full SkillsFuture Singapore API support for course runs, enrolments, assessments, grants, and claims
- **Multi-Role System**: 7 roles with dedicated dashboards — Learner, Trainer, Admin, Developer, Finance, Payroll, Training Provider
- **Multi-Tenant**: Same codebase deployed for multiple tenants on Coolify — Tertiary builds via **Dockerfile**, other tenants (Chariot, Intellisoft) build via **Docker Compose**
- **Financial Operations**: QuickBooks integration, personal/company invoice workflows, grant calculators, claim tracking, billing history
- **Singapore-Ready**: NRIC/FIN validation, UEN verification, WSQ/CASL/IBF course support, funding calculations
- **Automation**: Task Scheduler, webhooks, n8n workflows for trainer invitations, certificate generation, enrollment sync, and more
- **Support System**: Built-in ticket system for learner, trainer, and admin support
- **Agentic Workflows** (formerly SOP / Workflow Guides): Interactive documentation for all system workflows (Enrollment & Grant, Class Delivery, Finance, General)
- **External API**: 200+ REST endpoints including external integrations for third-party bots
- **Modern Stack**: Next.js 16, TypeScript, Tailwind CSS, PostgreSQL, Docker, deployed on Coolify

---

## Table of Contents

- [Features](#features)
- [User Roles](#user-roles)
- [Technology Stack](#technology-stack)
- [API Documentation](#api-documentation)
- [Project Structure](#project-structure)
- [Database Schema](#datab

[...截断...]

ase-schema)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [Deployment](#deployment)

## Design System & Themes

One shared style set serves every role (Admin, Training Provider, Finance, Payroll, Trainer, Developer, Learner):

- **Light theme by default** for every user and role (so learners on dark-mode phones get a light Course Feedback form). **System** (follow the device) is an explicit choice. A Light/Dark/System choice on Profile → Appearance or with the header sun/moon button is saved in the browser (`lmsThemePreference`) **and on the account** (`app_user.theme_preference`, shared with the mobile apps, via `PUT /api/profile/theme`), so sign-in applies the account's choice on any device (`lib/auth/accountThemePreference.ts`). The light theme matches the ai-mms back office (blue-tinted page, white bordered cards, navy text, solid-blue active menu item). Every text colour passes WCAG AA (4.5:1) in both themes.
- **Header profile area** in the ai-mms style: profile photo (`components/common/UserAvatar.tsx`, initials when there is no photo; Drive-hosted photos are fetched with the session token via `hooks/useAuthedImageSrc.ts`), a white dropdown with My Profile / Help and Support / Logout, and a readable date and time.
- **Tokens** (`styles/globals.css`) mapped into Tailwind (`tailwind.config.js`) — pages use semantic classes (`bg-surface`, `text-on-surface`, `text-muted`, `border-default`, `text-primary`, status colours) and shared component classes (`.card`, `.btn-*`, `.input`, `.table`, `.tabs`, `.chip-*`, `.nav-item`), never raw grey/hex colours.
- **Tenant brand colour** is applied per theme with an automatic contrast adjustment (`utils/colorUtils.ts`).
- **Mobile app badges in the header** (`components/common/AppStoreBadges.tsx`): outlined **App Store / Google Play** pills in the top nav for Learner (beside My Classes), Trainer (beside My Classes, Timer, Whiteboard and Poll, the last opening [Live Poll](https://alfredang.github.io/livepoll/); from the `xl` breakpoint), Developer (beside Course Management), Admin (beside Class Management, in place of the search bar) and Finance (beside TPG Management, in place of the search bar); for Admin and Finance the function search stays on ⌘K. The login screen shows the stores' black badges. Links are per tenant (`lib/mobileAppLinks.ts`: `MOBILE_APP_IOS_URL` / `MOBILE_APP_ANDROID_URL`, else `training_provider.app_support.iosUrl` / `androidUrl`); each badge appears only when its store link is set.
- **Calendars**: the Learner, Trainer and Admin calendars share one design system, `components/calendar/ClassCalendarKit.tsx` (FullCalendar themed from the design tokens; shared header, Prev / Today / Next + Day / Week / Month / List toolbar (the Admin Calendar adds Year, built on `@fullcalendar/multimonth`, showing a count of class days per date), en-GB dates, Monday first (also in the embedded Google Calendar), 24-hour times, one status-coloured chip per class day in one format: `<run ID> <course title>  Day k/n`, then `Trainer: <names>` and `No of Learners: <n>`). Singapore public holidays show on all three as a tinted day with the holiday's name (`lib/calendar/publicHolidays.ts`, from MOM's list; add the next year each mid-year). A trainer teaches one class at a time: on the Trainer and Admin calendars a class day whose trainer has another class at overlapping times that day is marked with a red dashed border and the note "⚠ Same trainer also on run <id> at this time" (`lib/trainers/trainerClashOverlap.ts`; a day class and an evening class do not clash). A learner can open their class on the Learner Calendar to see its facts, trainer names and sessions (`/api/calendar/class-info`, learner view: no other learners, no trainer emails). All three calendars show WSQ courses only (CASL and IBF included): this TMS schedules and manages the funded TGS classes, and a non-WSQ class (course code C + digit) is scheduled and managed on the storefront's 