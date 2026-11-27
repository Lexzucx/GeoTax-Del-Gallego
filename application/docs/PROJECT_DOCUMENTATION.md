# GeoTax Del Gallego — Project Documentation

## 1. Project overview

GeoTax is an academic prototype of an integrated web-based GIS-enabled real property information and assessment support system for the Municipal Assessor's Office of Del Gallego. It aims to centralize sample property records and make information easier for authorized users to search, review, and view geographically.

## 2. Intended user groups

| User group | Intended tasks in the prototype |
|---|---|
| Property Owner / Taxpayer | View the property record linked to their account |
| Assessor / Assessor Staff | Search, create, update, and review property records; add assessment history |
| Treasurer / Tax Staff | View property and assessment information; export the property register |
| Officials / Management | Review records and export the property register |
| System Administrator | Manage application users and records through Django admin |

## 3. Main user journey

1. The user opens the GeoTax sign-in page.
2. The user signs in using an assigned account.
3. The dashboard displays record counts and recently updated properties visible to that account.
4. The user opens the property register and searches by parcel ID, owner, address, status, or barangay.
5. The user selects a record to review property and assessment information.
6. An assessor can add or update a property record and enter an assessment history item.
7. The user may open the GIS map and select a marker to navigate to a property record.
8. Authorized office roles may export the register to CSV.

## 4. Interaction and accessibility notes

The interface uses a consistent left navigation, clear page titles, labels on form controls, visible status text in addition to status colour, keyboard-operable links and buttons, responsive layouts, and clear success/error messages. The map includes a textual note that its sample coordinates are illustrative; the property register remains available as a non-map alternative.

This is a prototype-level accessibility implementation, not a certified ISO 9241-210 or WCAG conformance audit. A formal evaluation with representative users and assistive technologies is still required.

## 5. Data model

- **User:** username, password hash, contact email, and application role.
- **Taxpayer:** sample owner name and contact information, optionally linked to a login account.
- **Property:** parcel ID, owner, barangay, address, property type, land area, market value, assessed value, optional latitude/longitude, status, declaration reference, and notes.
- **PropertyAssessment:** property, assessment year, market value, assessed value, reference, remarks, and preparer.
- **AuditLog:** actor, action, object reference, details, and timestamp.

## 6. Technical stack

- Python and Django web framework
- SQLite local database
- HTML templates, CSS, and JavaScript
- Leaflet for interactive map presentation
- OpenStreetMap tiles for the basemap

## 7. Scope exclusions

This prototype does not process online tax payments, produce official tax due, calculate official assessed values, authenticate against municipal records, or replace official cadastral/assessment systems. These functions require authorized rules, integrations, data, review, and approval; they are intentionally not represented as working features.

## 8. Test data and privacy

All records created by `seed_demo` are fictional and use reserved example email addresses, dummy phone numbers, fake references, and approximate demonstration points. Do not place real citizen data in this academic build.

## 9. Current implementation status

The generated project includes a local Django application, custom roles, authentication, property record views/forms, assessment history, GIS marker map, CSV export, audit entries, admin registration, migrations, and a repeatable demo-data command. It has not been deployed to a public hosting provider and has not been connected to live municipal datasets.
