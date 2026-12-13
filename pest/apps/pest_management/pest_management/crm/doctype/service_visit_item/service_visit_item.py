# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class ServiceVisitItem(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		item: DF.Link
		parent: DF.Data
		parentfield: DF.Data
		parenttype: DF.Data
		qty_used: DF.Float
		rate: DF.Currency
		remarks: DF.SmallText | None
		uom: DF.Literal["Nos", "Kg", "Gram", "Litre", "Millilitre", "Bottle", "Packet", "Sachet", "Box", "Bag", "Can", "Drum", "Set", "Meter", "Square Meter"]
		value: DF.Currency
	# end: auto-generated types

	_DOCTYPE_NAME = "Service Visit Item"
