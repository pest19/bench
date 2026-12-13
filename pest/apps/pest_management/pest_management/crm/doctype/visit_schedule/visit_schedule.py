# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class VisitSchedule(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		assigned_technician: DF.Link
		customer: DF.Link
		end_time: DF.Time | None
		property: DF.Data | None
		route: DF.Link
		scheduled_date: DF.Date
		scheduling_notes: DF.SmallText | None
		start_time: DF.Time | None
		status: DF.Literal["Planned", "Assigned", "In Progress", "Completed", "Cancelled", "Rescheduled"]
		visit_instructions: DF.SmallText | None
		work_order: DF.Link
	# end: auto-generated types

	_DOCTYPE_NAME = "Visit Schedule"
