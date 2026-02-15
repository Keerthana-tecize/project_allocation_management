# Copyright (c) 2026, Administrator and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ProjectAllocation(Document):
	def on_update(self):
		self.update_project_allocation()


	def update_project_allocation(self):
		"""Method to update the project allocation details
			in the Project doctype based on the entries in the 
			Project Allocation doctype.
		"""
		for allocation in self.project_allocation_details:
			if allocation.project:
				project = frappe.get_doc("Project", allocation.project)
				if  not project:
					return
				project.append("project_allocation_details",{
					"employee": allocation.employee,
					"employee_name": allocation.employee_name,
					"role": allocation.role_in_project,
				})
				project.save()
