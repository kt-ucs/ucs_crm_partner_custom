{
    "name": "ucs_crm_partner",
    "version": "19.0.1.0",
    "category": "crm",
    "summary": "crm customization",
    "author": "Your Name",
    "license": "LGPL-3",
    "depends": ["base","crm","contacts"],

    "data": [
    "views/type_of_investment_views.xml",
    "views/zone_of_interest_views.xml",
    "views/crm_lead_views.xml",
    "views/res_partner_views.xml",
    "security/ir.model.access.csv",

    ],

    "application": True,
    "installable": True,
}
