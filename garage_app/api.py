import frappe


@frappe.whitelist()
def get_booking(booking):

    doc = frappe.get_doc(
        "Service Booking",
        booking
    )

    return {
        "customer": doc.customer,
        "vehicle": doc.vehicle,
        "status": doc.status,
        "estimate_price": doc.estimate_price,
        "assigned_mechanic": doc.assigned_mechanic,
        "assigned_rider": doc.assigned_rider
    }
