# Design Handoff Documentation — GeoTax Del Gallego

**Project title:** Proposed GeoTax Del Gallego: An Integrated Web-Based GIS-Enabled Real Property Information and Assessment Support System for the Municipal Assessor’s Office.

**Date:** November 27, 2026  
**Repository:** Add the actual Git URL after publishing.

## 1. About the Project
GeoTax Del Gallego is a proposed web-based system intended to organize real property information and support assessment-related work in the Municipal Assessor’s Office. Its GIS-enabled component is intended to help staff locate and search mapped property parcels alongside associated property records.

Core scope: property information management; record review and validation; assessment and tax-declaration information support; GIS parcel mapping/search; and reports.

Online tax payment processing is not part of the previously established scope.

## 2. Users of the System
| User | Purpose |
|---|---|
| Property Owner / Taxpayer | View permitted information and submit inquiries or requests if approved by office policy |
| Assessor / Assessor Staff | Maintain and validate records, support assessment work, and search parcels |
| Treasurer / Tax Staff | Refer to authorized assessment and tax-declaration information |
| Officials / Management | Review summaries and operational reports |
| System Administrator | Manage user accounts, roles, and access |

## 3. Pages and Navigation
Suggested routes (confirm against the actual implementation):
| Area | Suggested route | Purpose |
|---|---|---|
| Login | `/login` | Authenticate the user |
| Dashboard | `/dashboard` | Role-based summaries |
| Property Records | `/properties` | Search and manage records |
| Property Details | `/properties/:id` | View a selected property |
| GIS Parcel Map | `/map` | View and search mapped parcels |
| Assessment | `/assessments` | Assessment-related information |
| Tax Declaration | `/tax-declarations` | Authorized declaration information |
| Reports | `/reports` | Authorized reports |
| User Management | `/users` | Administrator-only account and role management |

Navigation must show the active page, respect user roles, and provide a clear path between a selected map parcel and its linked property record.

## 4. Design and Colors
Use a professional municipal-government interface with readable typography, clear hierarchy, restrained colors, and accessible contrast. Exact brand colors, font, logo, and spacing must come from the approved GeoTax design file; these values are not confirmed in the project history. Map parcel states must not rely on color alone.

## 5. What Each Page Should Show
- **Dashboard:** role-appropriate summaries and shortcuts.
- **Property Records:** searchable list and clear record details using only office-approved fields.
- **GIS Parcel Map:** parcel display, selection, map navigation, legend, and linked record access. Show a useful empty/error state when map data is unavailable.
- **Assessment / Tax Declaration:** structured authorized information; use only approved office rules and formulas.
- **Reports:** filters, generation time, and authorized summaries.
- **User Management:** account and role management for administrators.

## 6. Shared Code and Components
Recommended reusable components: application layout, role-aware navigation, search/filter controls, property table/detail panel, GIS map and legend, assessment summaries, forms and validation, status indicators, report filters, and loading/empty/error states. Confirm the framework, router, mapping library, and styling system from the actual repository.

## 7. How Buttons and Features Should Work
| Feature | Expected behavior |
|---|---|
| Search / Filter | Find records or parcels using supported fields |
| Open Record | Open selected property details |
| Select Parcel | Highlight parcel and show linked record information when available |
| Add / Edit | Validate permissions and inputs before saving |
| Assessment actions | Follow approved office rules |
| Reports | Generate from available records and selected filters |
| Logout | End session and return to login |

## 8. Technologies and Data
The exact technology stack is not confirmed. Document the actual frontend, backend/API, database, GIS library/service, authentication method, and deployment platform after inspecting the code.

High-level data areas: property records; parcel/location data; assessment and tax-declaration data; user/access records. Confirm detailed fields, validation, relationships, and retention rules with the office. Never commit real personal data or credentials.

## 9. How to Run the Project
Use the commands from the actual repository. Clone the repo, install dependencies, configure environment variables safely, start the documented services, open the local URL, and test using designated test accounts and sample data. Check browser and server logs.

## 10. Final Checks
- Role-specific access is enforced.
- Search and filters work.
- Parcel selection links to the correct record.
- Empty, loading, and error states are clear.
- Forms validate and provide feedback.
- Assessment information follows approved rules.
- Reports match selected filters.
- Keyboard navigation, labels, focus, and contrast are checked.
- Responsive layouts are checked.
- No secrets or real personal data are committed.
- README and AI prompt log are included.

## 11. Current Project Status
The project purpose, high-level scope, and user groups are defined. A completed implementation, repository URL, deployed URL, final visual design, technology stack, and detailed workflows have not been confirmed. Update this handoff after inspecting the real project.
