import frappe


def _is_technician(user):
    if not user or user == "Administrator":
        return False

    from bloodtestnearme.api.dashboard import (
        SUPER_ADMIN_ROLES,
        _has_admin_role,
        _has_role,
        _has_technician_role,
        _user_roles,
    )

    roles = _user_roles(user)
    return (
        _has_technician_role(roles)
        and not _has_admin_role(roles)
        and not _has_role(roles, SUPER_ADMIN_ROLES)
    )


def _assignment_query(doctype, user):
    if not _is_technician(user):
        return None

    # This helper is only called with the two fixed DocTypes registered below.
    table = f"`tab{doctype}`"
    doctype_value = frappe.db.escape(doctype)
    user_value = frappe.db.escape(user)
    return (
        "{table}.`name` IN ("
        "SELECT `parent` FROM `tabUser Group Member` "
        "WHERE `parenttype` = {doctype_value} "
        "AND `parentfield` = 'technician_name' "
        "AND `user` = {user_value})"
    ).format(table=table, doctype_value=doctype_value, user_value=user_value)


def order_query_conditions(user):
    return _assignment_query("Order", user)


def offline_order_query_conditions(user):
    return _assignment_query("Offline Order", user)


def _assigned(doc, user):
    return any(row.user == user for row in (doc.get("technician_name") or []))


def _assignment_permission(doc, user):
    if not doc or not _is_technician(user):
        return True
    return _assigned(doc, user)


def order_has_permission(doc, user=None, permission_type=None):
    return _assignment_permission(doc, user or frappe.session.user)


def offline_order_has_permission(doc, user=None, permission_type=None):
    return _assignment_permission(doc, user or frappe.session.user)
