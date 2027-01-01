# Smart Business Operations — Odoo 18

A custom Odoo addon for managing customer service requests and converting approved work into Sales quotations.

## Features demonstrated
- Custom Odoo model (`smart.service.request`) and ORM relationships
- Workflow states and object-button methods
- Automatic sequence numbers (`SR/YYYY/0001`)
- Customer and employee assignment
- Priority, due dates, and overdue computation
- Kanban, list, form, and search views
- Chatter and activity mixin
- Access control through `ir.model.access.csv`
- Integration with Odoo Sales: create and open a quotation from a request

## Requirements
- Odoo 18.0
- PostgreSQL
- Odoo apps: Contacts (base), Discuss/Mail, and Sales

## Installation
1. Copy the `smart_business_operations` folder into your Odoo custom addons directory.
2. Restart the Odoo server.
3. Enable Developer Mode in Odoo.
4. Open Apps, click **Update Apps List**, and search for **Smart Business Operations**.
5. Install the module.
6. Open **Smart Operations → Service Requests**.

Example server command (adapt paths and database name to your setup):

```bash
./odoo-bin -d my_database -u smart_business_operations --addons-path=addons,custom_addons
```

## Demo walkthrough for an interview
1. Create a request for a customer and assign it to a user.
2. Set priority to High and choose a target completion date.
3. Move it from New to In Progress, then Waiting for Customer, then Completed.
4. Add a service/product and quantity.
5. Click **Create Quotation** and show the linked quotation in Odoo Sales.
6. Use the Kanban grouping and search filters to show workflow visibility.

## Suggested interview explanation
"I developed a custom Odoo 18 module for service operations. I created a model using the Odoo ORM, configured access rights and sequences, built kanban/list/form/search views, implemented workflow transitions, and integrated the request with Odoo Sales to generate quotations."

## Notes
This is a portfolio starter module, not a production deployment. Before production use, add role-specific access groups, company-specific record rules, automated tests, and business-specific validation. Test it against the exact Odoo 18 build used by your target environment.
