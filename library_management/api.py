import frappe


def custom_logic(doc, method=None):
    frappe.msgprint("Hook executed!")

import frappe


import frappe


@frappe.whitelist()
def process_library_members():
    Member = frappe.qb.DocType("library member")
    Membership = frappe.qb.DocType("Library Membership")

    query = (
        frappe.qb.from_(Member)
        .join(Membership)
        .on(Member.name == Membership.library_member)
        .select(
            Member.name,
            Member.full_name,
            Member.email_adderss,
            Membership.name.as_("membership_name"),
            Membership.from_date,
            Membership.to_date,
            Membership.paid,
        )
        .limit(10)
    )

    results = query.run(as_dict=True)

    if results:
        doc = frappe.get_doc("library member", results[0].name)
        doc.full_name = "Updated Member"
        doc.save()

    for row in results:
        frappe.db.set_value(
            "library member",
            row.name,
            "phone",
            "9999999999"
        )
    return results