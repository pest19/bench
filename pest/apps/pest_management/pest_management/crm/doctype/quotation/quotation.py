# Copyright (c) 2026, Md sharieff and contributors
# For license information, please see license.txt

# import frappe
import io
import qrcode
import frappe
from frappe.model.document import Document
from frappe.utils.file_manager import save_file
#from frappe.model.document import Document


class Quotation(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from pest_management.crm.doctype.quotation_item.quotation_item import QuotationItem

		amended_from: DF.Link | None
		approval_date: DF.Datetime | None
		approval_remarks: DF.SmallText | None
		approved_by: DF.Link | None
		chemical_cost: DF.Currency
		customer_message: DF.TextEditor | None
		discount: DF.Percent
		discount_amount: DF.Currency
		grand_total: DF.Currency
		gst: DF.Percent
		gst_amount: DF.Currency
		labour_cost: DF.Currency
		lead: DF.Link
		lead_contact_number: DF.Data | None
		lead_email: DF.Data | None
		lead_name: DF.Data | None
		line_items: DF.Table[QuotationItem]
		payment_qr: DF.AttachImage | None
		payment_terms: DF.SmallText | None
		quotation_date: DF.Date | None
		service_package: DF.Literal["SELECT SERVICE PACKAGE", "ANNUAL PAYMENTS", "MONTHLY PAYMENTS", "CALL BASIS", "HALF YEARLY", "SINGLE", "QUARTERLY"]
		signature: DF.Signature | None
		subtotal: DF.Currency
		survey_reference: DF.Link
		validity: DF.Date | None
		workflow_state: DF.Literal["Draft", "Manager Approval", "Sent", "Accepted", "Cancelled"]
	# end: auto-generated types

	_DOCTYPE_NAME = "Quotation"


class Quotation(Document):

    def validate(self):
        self.generate_payment_qr()

    def generate_payment_qr(self):
        upi_id = "6305064768-5@ybl"
        payee_name = "Pest Management"

        upi_url = (
            f"upi://pay?"
            f"pa={upi_id}"
            f"&pn={payee_name}"
            f"&am={self.grand_total:.2f}"
            f"&cu=INR"
        )

        qr = qrcode.make(upi_url)

        buffer = io.BytesIO()
        qr.save(buffer, format="PNG")

        file_doc = save_file(
            f"{self.name}-payment-qr.png",
            buffer.getvalue(),
            self.doctype,
            self.name,
            is_private=0
        )

        self.payment_qr = file_doc.file_url
