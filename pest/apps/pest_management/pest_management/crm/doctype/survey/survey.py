# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Survey(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from pest_management.crm.doctype.survey_photo.survey_photo import SurveyPhoto

		address: DF.SmallText | None
		affected_area: DF.Float
		estimated_cost: DF.Currency
		gps: DF.Geolocation | None
		lead: DF.Link
		lead_contact_number: DF.Data | None
		lead_email: DF.Data | None
		lead_name: DF.Data | None
		problem_category: DF.Literal["SELECT PROBLEM CATEGORY", "GENERAL INSECT PROBLEM", "RODENT PROBLEM", "WHITE ANT / TERMITE PROBLEM", "MOSQUITO PROBLEM", "FLIES PROBLEM", "FOGGING REQUIREMENT", "SEWAGE / WASTE WATER PROBLEM"]
		property: DF.Data
		property_photos: DF.Table[SurveyPhoto]
		recommendations: DF.Text | None
		remarks: DF.Text | None
		service_personnel: DF.Link | None
		severity: DF.Literal["Low", "Medium", "High", "Critical"]
		signature: DF.Signature | None
		suggested_chemical: DF.Data | None
		survey_date: DF.Date
		voice_note: DF.Attach | None
	# end: auto-generated types

	_DOCTYPE_NAME = "Survey"
