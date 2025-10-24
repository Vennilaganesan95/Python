# ===== Gym Membership Management =====

# ===== Member Class =====
class Member:
    total_members = 0  # Class variable to track total members

    def __init__(self, name, age):
        self.name = name
        self.age = age
        self.sessions = []
        Member.total_members += 1

    def register_sessions(self, *sessions):
        """Book multiple sessions using *args"""
        for session in sessions:
            self.sessions.append(session)
            print(f"{self.name} registered for session: {session}")

    @classmethod
    def show_total_members(cls):
        print(f"Total members registered: {cls.total_members}")

    def __repr__(self):
        return f"Member({self.name}, Age: {self.age}, Sessions: {self.sessions})"


# ===== Trainer Class =====
class Trainer:
    def __init__(self, name, specialty):
        self.name = name
        self.specialty = specialty
        self.assigned_members = []

    def assign_member(self, member):
        self.assigned_members.append(member)
        print(f"{self.name} assigned to member {member.name}")

    def __repr__(self):
        return f"Trainer({self.name}, Specialty: {self.specialty})"


# ===== Schedule Class =====
class Schedule:
    def __init__(self, day, time):
        self.day = day
        self.time = time

    def __repr__(self):
        return f"{self.day} at {self.time}"


# ===== Subscription Class =====
class Subscription:
    def __init__(self, member, start_date, duration_months):
        self.member = member
        self.start_date = start_date
        self.duration_months = duration_months

    def __repr__(self):
        return f"Subscription({self.member.name}, Start: {self.start_date}, Duration: {self.duration_months} months)"


# ===== Example Usage =====

# Create Trainers
trainer1 = Trainer("John", "Weight Training")
trainer2 = Trainer("Emily", "Yoga")

# Create Members
member1 = Member("Alex", 25)
member2 = Member("Liam", 30)

# Book multiple sessions using *args
member1.register_sessions("Monday 6AM", "Wednesday 6AM")
member2.register_sessions("Tuesday 7AM", "Thursday 7AM", "Saturday 8AM")

# Assign trainers
trainer1.assign_member(member1)
trainer2.assign_member(member2)

# Show total members
Member.show_total_members()

# Create Subscriptions
sub1 = Subscription(member1, "2025-09-01", 6)
sub2 = Subscription(member2, "2025-09-05", 12)

# Print member and subscription info
print(member1)
print(sub1)
print(member2)
print(sub2)
