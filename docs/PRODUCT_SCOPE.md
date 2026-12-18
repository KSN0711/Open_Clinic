# OpenClinic — Product Scope v0.1

## Product decision record

- Deployment: local and cloud, with shared application architecture.
- Initial customer: individual doctors and small clinics; multi-doctor support is part of the design.
- Business model: free open-source software; optional paid hosting, implementation, and support may be offered without withholding essential clinical workflows.
- Product direction: clinic operating system, with a future ecosystem for laboratories, pharmacies, and patients.
- Licence: AGPL-3.0.

## Release 0.1 — Foundation

- Clinic registration and first administrator account.
- Secure password hashing.
- Short-lived access tokens.
- Authenticated current-user endpoint.
- Clinic identifier included in the authenticated identity context.

## Release 0.2 — Patient registry

- Patient demographics and contact details.
- Unique clinic-local patient number.
- Search and pagination.
- Patient profile and visit timeline.
- Clinic-scoped authorization enforced on every query.

## Release 0.3 — Appointments and queue

- Provider schedules and appointment slots.
- Booking, cancellation, rescheduling, and arrival status.
- Daily queue view.

## Release 0.4 — Consultation records

- Encounter notes and observations.
- Author and timestamps for every entry.
- Corrections as amendments rather than silent overwrites.

## Release 0.5 — Prescriptions and billing

- Clinician-authored prescriptions with printable output.
- Invoice and payment records.
- No autonomous diagnosis or medication recommendation.

## Non-functional requirements

- Tenant isolation must be tested, not assumed.
- TLS in transit in every deployed environment.
- Encryption at rest for database, backups, and document storage.
- Audit events for viewing, creating, changing, exporting, and deleting sensitive records.
- Tested backup restoration, not merely successful backup creation.
- Least-privilege roles and administrator-controlled staff lifecycle.
- Data export and documented retention/deletion processes.
- Accessibility, responsive layouts, and a low-bandwidth workflow.

## Safety and compliance gate

Before handling real patient information, obtain a jurisdiction-specific legal/privacy review, define clinic controller/processor responsibilities, complete a threat model and security assessment, and validate clinical forms and workflows with qualified clinicians. This development prototype is not certified or approved for clinical use.
