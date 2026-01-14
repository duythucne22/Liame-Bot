// ============================================
// COMPREHENSIVE EMAIL AUTOMATION RULES
// Designed for demo with test email population
// ============================================

// ============================================
// SECTION 1: PRIORITY & URGENT EMAILS
// ============================================

// Rule 1a: Boss emails - Priority handling
if sender contains "john.smith@company.com" then tag "priority" and star;

// Rule 1b: Manager communications - Important
if sender contains "manager@company.com" then tag "important" and star;

// Rule 1c: Urgent subjects - Always flag
if subject contains "urgent" or subject contains "critical" then tag "urgent" and star;


// ============================================
// SECTION 2: SECURITY & COMPLIANCE
// ============================================

// Rule 2a: Security alerts - Isolate and flag
if subject contains "security" or subject contains "verify account" then tag "security" and star;

// Rule 2b: Security-related sender
if sender contains "security@company.com" then tag "security" and star;

// Rule 2c: Policy documents - Must review
if sender contains "hr@company.com" and has attachment then tag "policy" and star;


// ============================================
// SECTION 3: VENDOR & FINANCIAL
// ============================================

// Rule 3a: Invoices and billing - Auto-flag
if sender contains "billing@" or sender contains "invoice@" then tag "billing" and star;

// Rule 3b: Financial reports - Keep organized
if sender contains "finance@company.com" and has attachment then tag "financial";

// Rule 3c: Subscription notices - Track
if subject contains "subscription" or subject contains "invoice" then tag "expense-tracking";


// ============================================
// SECTION 4: NEWSLETTERS & NOTIFICATIONS
// ============================================

// Rule 4a: GitHub notifications - Auto-archive (low priority)
if sender contains "notifications@github.com" then archive;

// Rule 4b: Newsletters - Auto-archive (general)
if sender contains "newsletter" or sender contains "noreply@newsletter" then archive;

// Rule 4c: Tech weekly digest - Keep but organize
if subject contains "tech weekly" then tag "reading-list";


// ============================================
// SECTION 5: PROMOTIONAL & MARKETING
// ============================================

// Rule 5a: Delete promotional emails
if sender contains "promo" or sender contains "marketing" then delete;

// Rule 5b: Year-end sales - Delete
if subject contains "sale" or subject contains "discount" then delete;

// Rule 5c: Store emails with "deals" - Delete
if sender contains "deals@" then delete;


// ============================================
// SECTION 6: INTERNAL & ADMINISTRATIVE
// ============================================

// Rule 6a: HR announcements - Important
if sender contains "hr@" or sender contains "benefits@" then tag "hr" and star;

// Rule 6b: HR policy updates - Always flag
if sender contains "hr@" and subject contains "policy" then tag "policy-update" and star;

// Rule 6c: Benefits enrollment - Important deadline
if subject contains "benefits enrollment" or subject contains "enrollment closes" then tag "deadline" and star;


// ============================================
// SECTION 7: ACADEMIC & EDUCATIONAL
// ============================================

// Rule 7a: Professor emails - Important
if sender contains "@hcmiu.edu.vn" then tag "academic" and star;

// Rule 7b: Assignment notifications - Deadline tracking
if subject contains "assignment" then tag "deadline";

// Rule 7c: Class materials with attachments
if sender contains "@hcmiu.edu.vn" and has attachment then tag "course-material";


// ============================================
// SECTION 8: COMPLEX CONDITIONS (AND/OR)
// ============================================

// Rule 8a: Work documents - Must keep and flag
if (sender contains "company.com" or sender contains "@hcmiu.edu.vn") and has attachment then tag "review" and star;

// Rule 8b: Sensitive + Attachment combination
if (subject contains "security" or subject contains "urgent") and has attachment then tag "sensitive" and star;

// Rule 8c: Cloud/SaaS services - Organization
if (sender contains "cloudprovider.com" or sender contains "saasplatform.io") then tag "cloud-services";


// ============================================
// SECTION 9: CATCH-ALL & GENERAL
// ============================================

// Rule 9a: All emails with attachments get flagged
if has attachment then tag "has-attachment";

// Rule 9b: Subscription/Vendor updates - Organized
if subject contains "subscription" or subject contains "renewed" then tag "subscriptions";

// Rule 9c: Multiple actions example - Redirect and flag
if sender contains "finance@company.com" then tag "finance-dept" and star;