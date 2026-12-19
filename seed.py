"""Made-up demo history for a Hyderabad PG. No real people."""
LATE = "Late rent"
GUEST = "Guest stay"
DEPOSIT = "Deposit"
EXIT = "Early exit"
ROOM = "Room change"
OTHER = "Other"

# (date, tenant, category, request, decision, reason, outcome, outcome_note)
CASES = [
    ("2026-01-15", "Rahul", DEPOSIT, "Can I pay the deposit in two parts?", "Approved", "New joiner with an offer letter.", "Good", "Second part paid on time."),
    ("2026-02-04", "Arjun", LATE, "Can I pay rent 10 days late? My salary is delayed.", "Approved", "First delay in 14 months and he showed the HR email.", "Good", "Paid on day 9."),
    ("2026-02-18", "Sneha", GUEST, "Can my sister stay two nights?", "Approved", "Family member and an ID copy was shared.", "Good", "No issues."),
    ("2026-02-27", "Manasa", ROOM, "Can I move to a quieter room on the back side?", "Approved", "A room was vacant.", "Good", "Settled in well."),
    ("2026-03-03", "Meera", LATE, "Can I pay rent a week late? Company payroll moved to the 10th.", "Approved", "She shared the payroll notice from her company.", "Good", "Paid on the promised date."),
    ("2026-03-12", "Vamsi", EXIT, "Can I leave 3 weeks early without losing the deposit?", "Approved with conditions", "Transferred to another city and found a replacement tenant.", "Good", "Replacement joined before he left."),
    ("2026-04-05", "Kiran", LATE, "Can I pay rent 10 days late this month?", "Approved", "No reason given, but he sounded sincere. Did not ask for a date.", "Bad", "Paid 3 weeks late and needed two reminders."),
    ("2026-04-09", "Suresh", OTHER, "Can I keep a bike in the parking for a month?", "Approved", "Parking space was free.", "Good", "Removed after a month."),
    ("2026-04-20", "Aditya", GUEST, "Can a friend stay for a week?", "Declined", "House rule allows 3 nights. A week changes who lives here.", None, ""),
    ("2026-05-06", "Ravi", LATE, "Can I pay rent 10 days late? My salary is delayed.", "Declined", "Was travelling and said no without checking his payment record.", None, ""),
    ("2026-05-18", "Swathi", DEPOSIT, "Can I pay the deposit in three parts?", "Approved with conditions", "Written schedule, and the room key was given after the first part.", "Bad", "Missed the third part and needed reminders for a month."),
    ("2026-06-04", "Divya", LATE, "Can I pay rent 12 days late? A client payment is stuck.", "Approved with conditions", "Asked for a written payment date and got one.", "Good", "Paid on the written date."),
    ("2026-06-12", "Lavanya", GUEST, "Can my parents stay four nights?", "Approved with conditions", "Parents visiting. She agreed to an extra cleaning charge and shared ID.", "Good", "Left the room clean."),
    ("2026-06-25", "Teja", EXIT, "Can I leave mid-month and get a refund for the unused days?", "Declined", "Rent is monthly and no notice was given.", None, ""),
    ("2026-07-03", "Harsha", LATE, "Can I pay rent 10 days late again? Salary delayed again.", "Approved", "Third delay in four months, but he promised to fix it.", "Bad", "Paid half on the date and the rest after 5 weeks."),
    ("2026-07-21", "Imran", DEPOSIT, "Can I delay the deposit until my first salary?", "Declined", "Policy: a room is not held without a deposit.", None, ""),
    ("2026-07-30", "Prasad", ROOM, "Can I switch to a single room mid-month?", "Approved with conditions", "He pays the rent difference from the move date.", "Good", "Paid the difference."),
    ("2026-08-05", "Nikhil", LATE, "Can I pay rent two weeks late?", "Declined", "His two earlier delays ended in unpaid dues.", "Good", "Arranged the money and paid on day 3 anyway."),
    ("2026-08-22", "Rohit", GUEST, "Can my friend stay three nights for an interview?", "Approved", "ID shared and neighbours informed.", "Bad", "Guest came in at 2 AM and caused a noise complaint."),
    ("2026-09-04", "Pooja", LATE, "Can I pay rent 8 days late? My bonus is delayed.", "Approved with conditions", "Long tenancy. Required a written date and a message on the day.", "Good", "Paid a day early."),
    ("2026-09-09", "Bhavana", EXIT, "Can I leave one week early with the full deposit back?", "Approved", "Relocation letter shown and the room was left clean.", "Good", "Room re-let within two days."),
    ("2026-09-27", "Madhavi", OTHER, "Can I use the common kitchen after 11 PM?", "Declined", "The kitchen closes at 11 PM for the neighbours.", None, ""),
    ("2026-10-02", "Keerthi", DEPOSIT, "Can I pay the deposit in two parts?", "Approved", "Offer letter shown.", "Good", "Paid on time."),
    ("2026-10-14", "Anusha", GUEST, "Can my cousin stay two nights?", "Approved with conditions", "Entry before 10 PM and ID shared.", "Good", "No complaints."),
    ("2026-10-28", "Neha", ROOM, "Can I swap rooms with my friend next door?", "Declined", "The rooms are priced differently. Asked her to wait for month end.", None, ""),
    ("2026-11-04", "Sandeep", LATE, "Can I pay rent a week late? My employer changed its payroll vendor.", "Approved", "He showed the email from his employer.", None, ""),
    ("2026-11-18", "Chaitanya", EXIT, "Can I skip the notice period and get my deposit back?", "Declined", "No notice was given and the room had damage.", "Good", "Accepted the deduction without a dispute."),
]
FIELDS = ("date", "tenant", "category", "request", "decision", "reason", "outcome", "outcome_note")
DEMO = [dict(zip(FIELDS, row)) for row in CASES]
CATEGORIES = [LATE, GUEST, DEPOSIT, EXIT, ROOM, OTHER]
