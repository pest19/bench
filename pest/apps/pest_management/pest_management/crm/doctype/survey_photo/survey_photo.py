# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class SurveyPhoto(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		property_photo: DF.AttachImage | None
		remarks: DF.Data | None
	# end: auto-generated types

	_DOCTYPE_NAME = "Survey Photo"
