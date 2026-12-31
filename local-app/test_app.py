from app import redact
assert redact("Contact Ravi at ravi@example.com", ["Ravi"]) == "Contact [NAME] at [EMAIL]"
assert redact("Call 9876543210") == "Call [PHONE]"
