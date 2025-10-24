"""
Personal Digital Visiting Card Generator
"""

# Personal details
name = "Vennila Ganesan"
profession = "Software Developer"
contact = "Email: vennila@example.com | Phone: +968-1234-5678"

# Formatted visiting card using triple-quoted string and escape characters
card = """
===============================
\tPersonal Visiting Card
===============================

Name      : {0}
Profession: {1}
Contact   : {2}

===============================
""".format(name, profession, contact)

print(card)
