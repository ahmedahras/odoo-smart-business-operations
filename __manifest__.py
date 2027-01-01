{
    "name": "Smart Business Operations",
    "version": "18.0.1.0.0",
    "category": "Services/Operations",
    "summary": "Manage customer service requests and convert approved work into sales quotations.",
    "description": """
Smart Business Operations
========================
A portfolio-ready Odoo module demonstrating custom models, ORM relations,
workflow states, access rights, chatter, sequence generation, views, and
integration with Odoo Sales.
    """,
    "author": "Portfolio Project",
    "license": "LGPL-3",
    "depends": ["base", "mail", "sale_management"],
    "data": [
        "security/ir.model.access.csv",
        "data/sequence.xml",
        "views/service_request_views.xml",
    ],
    "application": True,
    "installable": True,
}
