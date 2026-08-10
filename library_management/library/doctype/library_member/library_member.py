# Copyright (c) 2026, mohana and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class librarymember(Document):
	def before_save(self):
		# Check if the member already exists
		self.full_name=f"{self.first_name} {self.last_name or ''}"
