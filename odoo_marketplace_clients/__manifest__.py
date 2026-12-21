{
    "name": "Marketplace Clients",
    "summary": """clients
                            """,
    "category": "Website",
    "version": "2.2.3",
    "sequence": 1,

    "license": "OPL-1",

    "description": """Odoo Multi Vendor Marketplace""",
    "depends": [
        'odoo_marketplace','sgs_service_request_portal'
    ],
    "data": [

        'security/ir.model.access.csv',
        'security/ir.rule.xml',
        'views/menus.xml',

    ],

    "application": True,
    "installable": True,
    "auto_install": False,
    "price": 299,
    "currency": "USD",
}
