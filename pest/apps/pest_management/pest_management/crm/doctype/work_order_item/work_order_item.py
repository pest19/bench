# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class WorkOrderItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		amount: DF.Currency
		description: DF.SmallText | None
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		quantity: DF.Float
		rate: DF.Currency
		remarks: DF.SmallText | None
		service_type: DF.Literal["SELECT PROBLEM CATEGORY", "GENERAL INSECT PROBLEM", "RODENT PROBLEM", "WHITE ANT / TERMITE PROBLEM", "MOSQUITO PROBLEM", "FLIES PROBLEM", "FOGGING REQUIREMENT", "SEWAGE / WASTE WATER PROBLEM"]
	# end: auto-generated types

	_DOCTYPE_NAME = "Work Order Item"
