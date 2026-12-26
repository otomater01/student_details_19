# Student Details (`student_details_19`)

Student admissions, batch, fee, attendance and exam management for **Odoo 19**, with portal access and JSON APIs for a Next.js frontend.

| | |
|---|---|
| Version | 19.0.1.7.3 |
| Odoo | 19.0 |
| Depends on | `base`, `portal`, `website`, `mail` |
| License | LGPL-3 |
| Website | [otomater.com](http://otomater.com) |

## Features
- **Students:** public registration form, registration sequence, student records and portal
- **Academics:** courses, batches, coordinator assignment, enrollment, batch transfer with history
- **Fees:** fee structures, installments, payments, Razorpay webhook
- **Attendance:** backend and portal marking, sheet locking, reports with Excel export
- **Exams:** mark entry, publishing, parent mark reports
- **WhatsApp:** absent alerts and mark reports (HTTP gateway or Meta Cloud API)
- **Dashboard and API:** backend dashboard and `/api/sdm/*` JSON endpoints

## Structure
```
controllers/   Portal pages, JSON API, Razorpay webhook
models/        Business logic
views/         Backend and portal views
wizard/        Enrollment, transfer, report and coordinator wizards
security/      Groups, access rights, record rules
data/          Sequences
static/        CSS, JavaScript, OWL templates
tests/         Automated tests
docs/          Guides
```

## Installation
1. Place the module in your addons path as `student_details_19`.
2. Stop the Odoo service.
3. Install (use `-u` instead of `-i` to upgrade):
   ```bash
   ./odoo-bin -c <odoo.conf> -d <database> -i student_details_19 --stop-after-init
   ```
4. Start the Odoo service.

## Documentation
- [Attendance, WhatsApp, marks and API guide](docs/ATTENDANCE_GUIDE.md)
- [Demo guide](docs/DEMO_GUIDE.md) (demo or training databases only)
