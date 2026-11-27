# GeoTax Del Gallego

**Integrated Web-Based GIS-Enabled Real Property Information and Assessment Support System for the Municipal Assessor's Office of Del Gallego**

GeoTax is a Django academic prototype for managing sample property records, viewing illustrative parcel points on a GIS map, reviewing assessment information, and exporting a property register. It is designed as a complete starter project that can be run locally and extended for an HCI submission.

> **Important scope and safety notice:** This is a classroom prototype, not an official municipal system. All included owner names, parcel IDs, property values, reference numbers, and map points are fictional demonstration data. The map points are not cadastral boundaries or verified survey locations. Do not enter real taxpayer personal information or use these sample values for official assessment. Online tax payment processing is not included.

## Included features

- Sign-in with role-specific access for administrator, assessor, treasurer, management, and taxpayer demo accounts.
- Dashboard cards for total, verified, for-review, and needs-update records.
- Property register with keyword search and status/barangay filters.
- Property detail pages with owner, location, parcel, valuation, and reference information.
- Assessor-only property creation and editing.
- Assessor-only assessment history entry, including a unique property/year rule.
- Leaflet map view with clickable sample property markers and status colours.
- CSV export of the property register for authorized office roles.
- Basic activity log for record creation, update, assessment entry, and export.
- Django admin for managing users and records.
- SQLite database; no separate database server is required for local demonstration.

## Requirements

- Windows 10/11, macOS, or Linux.
- Python 3.12–3.15. For Python 3.15, this project uses Django 6.1.3 or later in the 6.1 series. Django 6.1.3 added Python 3.15 compatibility. See the official [Django 6.1 release notes](https://docs.djangoproject.com/en/6.1/releases/6.1/).
- Internet access for the Leaflet map library, OpenStreetMap tiles, and the optional Google Fonts loaded by the interface. The core property screens and SQLite database run locally.

## Run on Windows (PowerShell)

1. Extract the ZIP file.
2. Open the extracted `GeoTax_Del_Gallego` folder in VS Code.
3. Open **Terminal → New Terminal**. Confirm the terminal is in the same folder as `manage.py`.
4. Check which Python installations are available:

   ```powershell
   py -0p
   ```

5. Create a virtual environment. Use the launcher version that is installed on your PC; for Python 3.15:

   ```powershell
   py -3.15 -m venv .venv
   ```

   If you use Python 3.12, replace `3.15` with `3.12`.

6. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   If PowerShell blocks activation, run this once in the current terminal, then activate again:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\.venv\Scripts\Activate.ps1
   ```

7. Install Django:

   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

8. Create the local database tables:

   ```powershell
   python manage.py migrate
   python manage.py check
   python manage.py test
   ```

9. Load fictional demo accounts and records:

   ```powershell
   python manage.py seed_demo
   ```

10. Start the development server:

    ```powershell
    python manage.py runserver
    ```

11. Open **http://127.0.0.1:8000/** in your browser.

Stop the server with `Ctrl + C` in the terminal.

## Demo accounts

All accounts created by `python manage.py seed_demo` use this demo password:

`GeoTaxDemo2026!`

| Role | Username | Main access |
|---|---|---|
| Administrator | `admin` | Full access, admin tools, manage records |
| Assessor / Assessor Staff | `assessor` | View, add, edit properties; add assessment entries |
| Treasurer / Tax Staff | `treasurer` | View property and assessment information; export register |
| Officials / Management | `manager` | Read-only property review; export register |
| Property Owner / Taxpayer | `owner` | View only the property linked to the demo taxpayer account |

These accounts are intended only for local classroom demonstration. Change or remove the demo credentials before any deployment. Do not reuse these passwords.

## GitHub upload

The documentation-only repository created earlier is `https://github.com/Lexzucx/GeoTax-Del-Gallego.git`. To add this complete application to that existing repository:

1. Extract this project ZIP.
2. Copy the contents **inside** the extracted `GeoTax_Del_Gallego` folder into your existing local Git repository folder (the folder containing `.git`). Allow `README.md` and `docs/GeoTax_Del_Gallego_Design_Handoff.pdf` to be replaced by the application project versions. Keep the `.git` folder in place.
3. Open PowerShell in the existing repository folder and run:

   ```powershell
   git add -A
   git status
   git commit -m "Add GeoTax web application prototype"
   git push
   ```

4. Check that GitHub shows `manage.py`, `geotax/`, `accounts/`, `properties/`, `core/`, `templates/`, and `static/` at the repository root.

Do not copy the outer ZIP folder into the repository; copy its contents so that `manage.py` is at the repository root.

## Important limitations / future work

- No live connection to the Municipal Assessor's Office, Treasurer's Office, tax declaration database, or cadastral GIS data is included.
- No payment gateway, online tax payment, official tax computation, automated property valuation, or legal notice generation is implemented.
- Sample property map points are fictional. Accurate use would require approved geospatial datasets, coordinate reference checks, and authorized data validation.
- The map requires internet access to load Leaflet and OpenStreetMap map tiles. OpenStreetMap attribution is displayed in the map.
- This local development setup is not production-hardened. A real deployment needs a secure secret key, HTTPS, production settings, backups, audit and privacy controls, access review, and approval from the municipality.

## Project structure

```text
GeoTax_Del_Gallego/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── geotax/                  # Django project settings and routing
├── accounts/                # Custom user model and roles
├── properties/              # Property, taxpayer, assessment, audit models and views
├── core/                    # Dashboard
├── templates/               # Login, dashboard, register, detail, forms, map
├── static/                  # CSS and map JavaScript
├── docs/                    # Design handoff and project notes
└── prompts/                 # Prompt documentation template
```

## Suggested validation checklist

- [ ] Install dependencies and run migrations without errors.
- [ ] Run `python manage.py seed_demo`.
- [ ] Sign in as each demo role and check role-specific property visibility.
- [ ] As assessor, add a property and add an assessment entry.
- [ ] Search and filter the property register.
- [ ] Open the map and click a sample marker.
- [ ] Export the CSV as an authorized office role.
- [ ] Confirm that taxpayer account cannot create or edit property records.
- [ ] Capture screenshots of the working pages for the HCI submission.
