import frappe
from frappe.model.document import Document


class GarageJobCard(Document):

    def validate(self):

        if not self.observations:
            frappe.throw(
                "Observations are required."
            )

        if not self.parts_used:
            frappe.throw(
                "Please add Parts Used."
            )

        self.update_booking_status()


    def update_booking_status(self):

        if self.additional_work_required:

            frappe.db.set_value(
                "Service Booking",
                self.booking,
                "status",
                "Approval Pending"
            )

        elif self.quality_check_passed:

            frappe.db.set_value(
                "Service Booking",
                self.booking,
                "status",
                "QC Check"
            )

        else:

            frappe.db.set_value(
                "Service Booking",
                self.booking,
                "status",
                "QC Failed"
            )
