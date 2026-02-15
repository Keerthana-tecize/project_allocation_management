// Copyright (c) 2026, Administrator and contributors
// For license information, please see license.txt

frappe.ui.form.on("Project Allocation", {
    setup: function(frm) {
        frm.set_query("employee", "project_allocation_details", function(doc) {
            return {
                filters: {
                    department: doc.department
                }
            };
        });
    }
});

