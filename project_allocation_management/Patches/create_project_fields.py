# Copyright (c) 2026, Teciza and contributors
# For license information, please see license.txt


from frappe.custom.doctype.custom_field.custom_field import create_custom_fields

def execute():
	create_custom_fields({
		"Project": [
			{	
				"label": "Allocation Details",
				"fieldname": "section_break_allocation",
				"fieldtype": "Section Break",
				"insert_after": "sales_order",
				"collapsible": 1,
			},
			{
				"fieldname": "project_allocation_details",
				"fieldtype": "Table",
				"options": "Project Allocated Employees",
				"label": "Project Allocated Employees",
				"insert_after": "section_break_allocation",
			},
	
		]
	},
	update=False
	)