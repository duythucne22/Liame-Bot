// By sender
if sender contains "boss"              // substring match
if sender is "john@company.com"        // exact match
if sender starts with "john"           // prefix
if sender ends with "@company.com"     // domain match
if sender not contains "marketing"     // negative

// By subject
if subject contains "urgent"
if subject contains "meeting" or subject contains "deadline"
if subject starts with "FW:"           // forwarded emails

// By attachment
if has attachment                      // any attachment
if has attachment and subject contains "report"  // docs + keyword

// By time
if received within 24 hours
if received within 7 days
if received within 1 month