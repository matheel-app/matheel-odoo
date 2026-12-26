# Odoo manifest for the Matheel ZATCA Phase 2 connector (Odoo 18 Community and Enterprise).
{
    "name": "ZATCA Phase 2 E-Invoicing (Matheel) | الفوترة الإلكترونية زاتكا",
    "summary": "Free ZATCA Phase 2 connector: every posted invoice is cleared or reported, with QR and bilingual PDF/A-3. No certificates to manage.",
    "description": "Posted customer invoices and credit notes are filed with ZATCA through the Matheel API (matheel.app).",
    "version": "18.0.1.2.0",
    "category": "Accounting/Localizations/EDI",
    "author": "Matheel",
    "website": "https://matheel.app/odoo",
    "license": "LGPL-3",
    "depends": ["l10n_sa"],
    "data": [
        "data/ir_cron.xml",
        "views/res_config_settings_views.xml",
        "views/account_move_views.xml",
        "views/account_tax_views.xml",
        "views/res_partner_views.xml",
    ],
    "images": ["static/description/banner.png"],
    "installable": True,
    "application": False,
}
