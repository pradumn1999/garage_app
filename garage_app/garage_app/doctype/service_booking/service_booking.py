import frappe
from frappe.model.document import Document


class ServiceBooking(Document):

    def validate(self):

        vehicle_type = frappe.db.get_value(
            "Customer Vehicle",
            self.vehicle,
            "vehicle_type"
        )

        package_type = frappe.db.get_value(
            "Service Package",
            self.packege,
            "type"
        )

        if vehicle_type != package_type:

            frappe.throw(
                "Vehicle Type and Package Type do not match"
            )

        self.auto_assign_mechanic()
        self.auto_assign_rider()
        self.validate_delivery()


    def auto_assign_mechanic(self):

        vehicle_type = frappe.db.get_value(
            "Customer Vehicle",
            self.vehicle,
            "vehicle_type"
        )

        mechanic = frappe.db.get_value(
            "Garage Mechanic",
            {
                "vehicle_type": vehicle_type,
                "available": 1
            }
        )

        if mechanic:
            self.assigned_mechanic = mechanic


    def auto_assign_rider(self):

        if self.pickup_required:

            rider = frappe.db.get_value(
                "Garage Rider",
                {
                    "available": 1
                }
            )

            if rider:
                self.assigned_rider = rider


    def validate_delivery(self):

        if self.status == "Delivered":

            job_cards = frappe.get_all(
                "Garage Job Card",
                filters={
                    "booking": self.name
                },
                fields=[
                    "quality_check_passed",
                    "additional_work_required"
                ]
            )

            if not job_cards:

                frappe.throw(
                    "Cannot Deliver without Garage Job Card."
                )

            jc = job_cards[0]

            if jc.additional_work_required:

                frappe.throw(
                    "Cannot Deliver. Approval Pending."
                )

            if not jc.quality_check_passed:

                frappe.throw(
                    "Cannot Deliver. QC Failed."
                )
