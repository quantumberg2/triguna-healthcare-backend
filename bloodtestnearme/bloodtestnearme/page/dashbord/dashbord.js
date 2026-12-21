frappe.pages['dashbord'].on_page_load = function () {
  // Keep navigation inside the current Desk tab. Including `/desk` here
  // makes Frappe treat this as a browser-level navigation in some versions.
  frappe.set_route('bloodtest-dashboard')
}
