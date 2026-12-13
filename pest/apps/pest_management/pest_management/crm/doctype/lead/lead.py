# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Lead(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		attachments: DF.Attach | None
		company_name: DF.Data | None
		contact_person: DF.Data | None
		converted_customer: DF.Link | None
		interested_services: DF.Literal["SELECT SERVICE", "GENERAL INSECT PEST CONTROL", "RODENT CONTROL", "WHITE ANT CONTROL SPOT", "PRE CONSTRUCTION ANTI TERMITE TREATMENT", "POST CONSTRUCTION ANTI TERMITE TREATMENT", "MOSQUITO CONTROL", "FLIES CONTROL", "FOGGING", "SEWAGE WATER TREATMENT"]
		lead_contact_number: DF.Phone | None
		lead_email: DF.Data | None
		lead_name: DF.Data
		lead_source: DF.Literal["Website", "Phone", "Email", "Referral", "Social", "Media", "Advertisement", "Walk-in", "Other"]
		notes: DF.Text | None
		property: DF.Data
		service_personnel: DF.Link | None
		timeline: DF.SmallText | None
		workflow_state: DF.Literal["Open", "Won", "Lost"]
	# end: auto-generated types

	_DOCTYPE_NAME = "Lead"
