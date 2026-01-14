// Example rule 1: Tag emails from boss
if sender is "ltnhanh@hcmiu.edu.vn" then tag "priority" and star;

// Example rule 2: Archive newsletters
if sender contains "newsletter" then archive;

// Example rule 3: Flag emails with attachments from work
if sender contains "company.com" and has attachment then tag "review" and star;

// Example rule 4: Delete promotional emails
if sender contains "promotions" or sender contains "marketing" then delete;

// Example rule 5: Tag security-related emails
if subject contains "security" or subject contains "verify" then tag "security" and star;