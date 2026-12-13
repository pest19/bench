# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class WorkOrder(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from pest_management.crm.doctype.work_order_item.work_order_item import WorkOrderItem

		cancellation_reason: DF.SmallText | None
		contact_email: DF.Data | None
		contact_number: DF.Phone | None
		contact_person: DF.Data | None
		customer: DF.Link | None
		customer_name: DF.Data | None
		internal_notes: DF.SmallText | None
		location_notes: DF.SmallText | None
		planned_service_date: DF.Date | None
		priority: DF.Literal["Low", "Normal", "High"]
		property: DF.Data | None
		quotation: DF.Link | None
		scheduling_notes: DF.SmallText | None
		service_address: DF.SmallText | None
		service_instructions: DF.TextEditor | None
		services: DF.Table[WorkOrderItem]
		status: DF.Literal["Draft", "Open", "Scheduled", "In Progress", "Completed", "Cancelled"]
		survey: DF.Link | None
		surveyor: DF.Link | None
		work_order_date: DF.Date | None
	# end: auto-generated types

	_DOCTYPE_NAME = "Work Order"
