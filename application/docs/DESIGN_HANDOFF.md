# GeoTax Del Gallego — Design Handoff

## Project purpose

A web-based GIS-enabled real property information and assessment support prototype for the Municipal Assessor's Office of Del Gallego. It supports property record search and review, map-based viewing of illustrative parcel points, assessment-history entry by assessors, and CSV reporting for authorized office roles.

## Visual direction

- **Overall style:** calm municipal-office workspace; professional, restrained, readable, responsive.
- **Primary colors:** deep green/navy sidebar (`#102b2b`), forest green action color (`#287a64`), pale green surface (`#e7f2ed`), warm off-white page background (`#f5f7f5`), white panels, muted gray-green text.
- **Typography:** Manrope for headings and DM Sans for body and controls.
- **Layout:** persistent left navigation on desktop, page header, consistent page title/action region, white bordered cards, and responsive single-column layouts on small screens.

## Main pages and navigation

| Page | URL | Purpose |
|---|---|---|
| Sign in | `/accounts/login/` | Authenticates assigned users |
| Overview | `/` | Role-filtered property statistics and recent records |
| Property records | `/properties/` | Search and filter visible records |
| Property detail | `/properties/<id>/` | Owner, location, valuation, status, and assessment history |
| New property | `/properties/new/` | Assessor/admin property encoding |
| Edit property | `/properties/<id>/edit/` | Assessor/admin record updates |
| New assessment | `/properties/<id>/assessments/new/` | Assessor/admin assessment-history entry |
| GIS map | `/properties/map/` | Clickable map markers for records with coordinates |
| CSV export | `/properties/export/csv/` | Authorized property register export |
| Django admin | `/admin/` | Administrator record and user maintenance |

## Shared components

- Left sidebar with overview, property records, GIS map, export link, admin link (for staff), and signed-in user information.
- Topbar with office context and municipality label.
- Page-heading pattern with eyebrow label, title, supporting description, and page-specific actions.
- Status labels: Verified, For Review, Needs Update, Archived. Each label includes text, not color alone.
- Search/filter controls, responsive tables, confirmation messages, and empty states.
- Form controls with visible labels and per-field validation feedback.

## Key interactions

1. Sign-in redirects to the dashboard.
2. Sidebar links open the matching workspace page.
3. Search and filters submit GET parameters and refine the property register.
4. Selecting a parcel ID opens its property detail.
5. Assessors and administrators can add and edit property records.
6. Assessors and administrators can add one assessment entry per property and assessment year.
7. The GIS map displays records with coordinates; clicking a marker opens a popup with record information and a link to the detail page.
8. Authorized office roles can download the visible property register as CSV.
9. Sign-out is submitted using a POST form with CSRF protection.

## Roles and access

- Administrator: full access and Django admin tools.
- Assessor: read, create, update property records; add assessment entries; export.
- Treasurer: read property and assessment information; export.
- Management: read property information; export.
- Taxpayer: read only the record linked to the taxpayer's user account.

## Implementation handoff

- Framework: Django 6.1 series.
- Database: SQLite for local classroom use.
- Map: Leaflet with OpenStreetMap tiles; internet access is required for the map assets and basemap.
- Main apps: `accounts`, `properties`, and `core`.
- Run instructions and demo accounts: see the root `README.md`.
- Existing PDF handoff: `docs/GeoTax_Del_Gallego_Design_Handoff.pdf`.

## Prototype status and known limitations

This generated project is a functional local prototype, not an official municipal system. All seeded property records, owners, values, reference numbers, and coordinates are fictional. Map points are illustrative, not parcel boundaries. The system does not calculate official tax, process payments, connect to municipal datasets, or produce official declarations. The current interface has not undergone a formal ISO 9241-210/WCAG certification audit or user acceptance testing.
