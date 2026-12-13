# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Customer(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		alternate_phone: DF.Phone | None
		billing_address: DF.SmallText | None
		city: DF.Data | None
		company_name: DF.Data | None
		contact_person: DF.Data | None
		customer_contact_number: DF.Phone | None
		customer_email: DF.Data | None
		customer_name: DF.Data
		customer_status: DF.Literal["Active", "Inactive"]
		customer_type: DF.Literal["Individual", "Company"]
		gstin: DF.Data | None
		notes: DF.Text | None
		pin_code: DF.Data | None
		source_lead: DF.Link | None
		state: DF.Data | None
	# end: auto-generated types

	_DOCTYPE_NAME = "Customer"
