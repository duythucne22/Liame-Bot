if subject contains "Security alert" or subject contains "recovered" or subject contains "2-Step" then move to "Security";
if subject contains "Gmail storage" then tag "Storage Alert";
if sender contains "student.hcmiu.edu.vn" then tag "University";
if subject contains "Engineer Intern" then move to "Job Offers";
if subject contains "Gợi ý kết bạn" then tag "Friend Suggestion";
if sender contains "facebookmail.com" then tag "Social Media";