
import csv
import json
import os
import uuid
from datetime import date, timedelta
from abc import ABC, abstractmethod

# FILE CONFIGURATION
CSV_FILE = "applications.csv"
JSON_FILE = "settings.json"
BACKUP_FILE = "backup.json"

FIELDS = [
    "ID", "Company", "Role", "Type", "Applied Date",
    "Status", "Follow Up", "Interview Date",
    "Interview Round", "Interview Notes"
]

STATUSES = [
    "Applied", "Assessment", "Interview",
    "Selected", "Rejected"
]


# STEP 1: ABSTRACT PARENT CLASS
class JobApplication(ABC):

    def __init__(self, aid, company, role, applied_date,
                 status="Applied", follow_up="",
                 interview_date="", interview_round="",
                 interview_notes=""):

        self.__id = aid
        self.__company = company
        self.__role = role
        self.__applied_date = applied_date
        self.__status = status
        self.__follow_up = follow_up
        self.__interview_date = interview_date
        self.__interview_round = interview_round
        self.__interview_notes = interview_notes

    @property
    def id(self):
        return self.__id

    @property
    def company(self):
        return self.__company

    @property
    def role(self):
        return self.__role

    @property
    def applied_date(self):
        return self.__applied_date

    @property
    def status(self):
        return self.__status

    @property
    def follow_up(self):
        return self.__follow_up

    @property
    def interview_date(self):
        return self.__interview_date

    @property
    def interview_round(self):
        return self.__interview_round

    @property
    def interview_notes(self):
        return self.__interview_notes

    def update_status(self, status):
        self.__status = status

    def set_follow_up(self, follow_up):
        self.__follow_up = follow_up

    def set_interview(self, interview_date, round_name):
        self.__interview_date = interview_date
        self.__interview_round = round_name

    def set_notes(self, notes):
        self.__interview_notes = notes

    @abstractmethod
    def description(self):
        pass

    def to_dict(self):
        return {
            "ID": self.id,
            "Company": self.company,
            "Role": self.role,
            "Type": self.description(),
            "Applied Date": self.applied_date,
            "Status": self.status,
            "Follow Up": self.follow_up,
            "Interview Date": self.interview_date,
            "Interview Round": self.interview_round,
            "Interview Notes": self.interview_notes
        }


# STEP 2: CHILD CLASSES (INHERITANCE)
class FullTimeApplication(JobApplication):

    def description(self):
        return "Full-Time"


class InternshipApplication(JobApplication):

    def description(self):
        return "Internship"


# STEP 3: SETTINGS USING JSON
def load_settings():
    default = {
        "alert_days": 7,
        "weekly_goal": 10
    }

    if not os.path.exists(JSON_FILE):
        with open(JSON_FILE, "w") as f:
            json.dump(default, f, indent=4)

    try:
        with open(JSON_FILE, "r") as f:
            settings = json.load(f)

        if not isinstance(settings, dict):
            raise ValueError("Invalid settings")

        return {
            "alert_days": int(settings["alert_days"]),
            "weekly_goal": int(settings["weekly_goal"])
        }

    except (json.JSONDecodeError, KeyError, ValueError, TypeError):
        with open(JSON_FILE, "w") as f:
            json.dump(default, f, indent=4)

        return default


# STEP 4: CREATE CSV FILE
def create_csv():
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()


# STEP 5: APPLICATION MANAGER
class ApplicationManager:

    def __init__(self):
        create_csv()
        self.applications = self.load_data()

    # LOAD RECORDS
    def load_data(self):
        applications = []

        try:
            with open(CSV_FILE, "r", newline="") as f:
                reader = csv.DictReader(f)

                for row in reader:
                    if not all(field in row for field in FIELDS):
                        continue

                    cls = (
                        FullTimeApplication
                        if row["Type"] == "Full-Time"
                        else InternshipApplication
                    )

                    try:
                        date.fromisoformat(row["Applied Date"])

                        if row["Interview Date"]:
                            date.fromisoformat(row["Interview Date"])

                        if row["Follow Up"]:
                            date.fromisoformat(row["Follow Up"])

                        app = cls(
                            row["ID"], row["Company"], row["Role"],
                            row["Applied Date"], row["Status"],
                            row["Follow Up"], row["Interview Date"],
                            row["Interview Round"], row["Interview Notes"]
                        )

                        applications.append(app)

                    except (ValueError, TypeError):
                        print("Skipped an invalid CSV record.")

        except (OSError, csv.Error):
            print("Could not read application file.")

        return applications

    # SAVE RECORDS
    def save(self):
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDS)
            writer.writeheader()

            for app in self.applications:
                writer.writerow(app.to_dict())

    # ADD APPLICATION
    def add_application(self):
        company = input("Company name: ").strip()
        role = input("Job role: ").strip()

        if not company or not role:
            print("Company and role cannot be empty!")
            return

        for app in self.applications:
            if (app.company.lower() == company.lower()
                    and app.role.lower() == role.lower()):
                print("This application already exists!")
                return

        print("1. Full-Time")
        print("2. Internship")

        choice = input("Select type: ")

        if choice not in ("1", "2"):
            print("Invalid application type!")
            return

        try:
            applied = date.fromisoformat(
                input("Applied date (YYYY-MM-DD): ")
            )

            if applied > date.today():
                print("Application date cannot be in the future!")
                return

        except ValueError:
            print("Invalid date format!")
            return

        cls = FullTimeApplication if choice == "1" else InternshipApplication

        aid = str(uuid.uuid4())[:8]

        app = cls(aid, company, role, applied.isoformat())

        self.applications.append(app)
        self.save()

        print("Application added successfully!")
        print("Application ID:", aid)

    # VIEW APPLICATIONS
    def view_applications(self):
        if not self.applications:
            print("No applications found!")
            return

        for app in self.applications:
            print("\nID:", app.id)
            print("Company:", app.company)
            print("Role:", app.role)
            print("Type:", app.description())
            print("Status:", app.status)
            print("Applied:", app.applied_date)
            print("Follow-up:", app.follow_up or "Not set")
            print("Interview:", app.interview_date or "Not set")

    # SEARCH APPLICATIONS
    def search_application(self):
        keyword = input("Enter company or role: ").strip().lower()

        if not keyword:
            print("Enter a search keyword!")
            return

        found = False

        for app in self.applications:
            if (keyword in app.company.lower()
                    or keyword in app.role.lower()):

                print(app.to_dict())
                found = True

        if not found:
            print("No matching application found!")

    # UPDATE STATUS
    def update_status(self):
        aid = input("Enter application ID: ").strip()

        for app in self.applications:
            if app.id == aid:
                for i, status in enumerate(STATUSES, 1):
                    print(i, status)

                choice = input("Select status: ")

                if not choice.isdigit() or not 1 <= int(choice) <= len(STATUSES):
                    print("Invalid status!")
                    return

                app.update_status(STATUSES[int(choice) - 1])
                self.save()

                print("Status updated successfully!")
                return

        print("Application not found!")

    # ADD INTERVIEW
    def add_interview(self):
        aid = input("Enter application ID: ").strip()

        for app in self.applications:
            if app.id == aid:
                try:
                    interview = date.fromisoformat(
                        input("Interview date (YYYY-MM-DD): ")
                    )

                    if interview < date.today():
                        print("Interview date cannot be in the past!")
                        return

                except ValueError:
                    print("Invalid date!")
                    return

                round_name = input("Interview round: ").strip()

                if not round_name:
                    print("Round name cannot be empty!")
                    return

                app.set_interview(interview.isoformat(), round_name)
                app.update_status("Interview")
                self.save()

                print("Interview details saved!")
                return

        print("Application not found!")

    # ADD INTERVIEW NOTES
    def add_notes(self):
        aid = input("Enter application ID: ").strip()

        for app in self.applications:
            if app.id == aid:
                notes = input("Enter interview preparation notes: ")

                app.set_notes(notes)
                self.save()

                print("Notes saved successfully!")
                return

        print("Application not found!")

    # ADD FOLLOW-UP DATE
    def add_follow_up(self):
        aid = input("Enter application ID: ").strip()

        for app in self.applications:
            if app.id == aid:
                try:
                    follow = date.fromisoformat(
                        input("Follow-up date (YYYY-MM-DD): ")
                    )

                    if follow < date.today():
                        print("Follow-up date cannot be in the past!")
                        return

                except ValueError:
                    print("Invalid date!")
                    return

                app.set_follow_up(follow.isoformat())
                self.save()

                print("Follow-up saved successfully!")
                return

        print("Application not found!")

    # REMINDERS
    def show_alerts(self):
        settings = load_settings()
        today = date.today()
        limit = settings["alert_days"]

        for app in self.applications:
            if app.status in ("Selected", "Rejected"):
                continue

            for label, value in [
                ("Follow-up", app.follow_up),
                ("Interview", app.interview_date)
            ]:
                if not value:
                    continue

                days = (date.fromisoformat(value) - today).days

                if 0 <= days <= limit:
                    print(app.company, label, "in", days, "days")

                elif days < 0:
                    print(app.company, label, "is overdue!")

    # APPLICATION ANALYTICS
    def show_analytics(self):
        total = len(self.applications)

        if total == 0:
            print("No application data!")
            return

        counts = {}

        for app in self.applications:
            counts[app.status] = counts.get(app.status, 0) + 1

        selected = counts.get("Selected", 0)
        rejected = counts.get("Rejected", 0)

        print("\n===== APPLICATION ANALYTICS =====")
        print("Total applications:", total)

        for status, count in counts.items():
            print(status, ":", count)

        print("Selection rate:",
              round(selected / total * 100, 2), "%")

        print("Rejection rate:",
              round(rejected / total * 100, 2), "%")

        print("Interview conversion rate:",
              round(counts.get("Interview", 0) / total * 100, 2), "%")

    # WEEKLY REPORT
    def weekly_report(self):
        today = date.today()
        start = today - timedelta(days=6)

        recent = [
            app for app in self.applications
            if start <= date.fromisoformat(app.applied_date) <= today
        ]

        goal = load_settings()["weekly_goal"]

        print("\n===== WEEKLY REPORT =====")
        print("Applications this week:", len(recent))
        print("Weekly goal:", goal)
        print("Remaining:", max(0, goal - len(recent)))

        for app in recent:
            print(app.company, "-", app.role)

    # JSON BACKUP
    def backup_data(self):
        data = [app.to_dict() for app in self.applications]

        with open(BACKUP_FILE, "w") as f:
            json.dump(data, f, indent=4)

        print("Backup created successfully!")

    # RESTORE BACKUP
    def restore_data(self):
        try:
            with open(BACKUP_FILE, "r") as f:
                data = json.load(f)

            if not isinstance(data, list):
                raise ValueError("Invalid backup")

            restored = []

            for row in data:
                if not isinstance(row, dict):
                    raise ValueError("Invalid record")

                if not all(field in row for field in FIELDS):
                    raise ValueError("Missing fields")

                if row["Type"] not in ("Full-Time", "Internship"):
                    raise ValueError("Invalid application type")

                if row["Status"] not in STATUSES:
                    raise ValueError("Invalid status")

                date.fromisoformat(row["Applied Date"])

                if row["Follow Up"]:
                    date.fromisoformat(row["Follow Up"])

                if row["Interview Date"]:
                    date.fromisoformat(row["Interview Date"])

                cls = (
                    FullTimeApplication
                    if row["Type"] == "Full-Time"
                    else InternshipApplication
                )

                app = cls(
                    row["ID"], row["Company"], row["Role"],
                    row["Applied Date"], row["Status"],
                    row["Follow Up"], row["Interview Date"],
                    row["Interview Round"], row["Interview Notes"]
                )

                restored.append(app)

            self.applications = restored
            self.save()

            print("Backup restored successfully!")

        except FileNotFoundError:
            print("Backup file not found!")

        except (json.JSONDecodeError, KeyError, ValueError, TypeError):
            print("Backup file contains invalid data!")

        except OSError:
            print("Unable to restore backup!")


# STEP 6: MAIN MENU
def main():

    manager = ApplicationManager()
    load_settings()

    while True:
        print("\n========== CAREERTRACK ==========")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Search Application")
        print("4. Update Status")
        print("5. Add Interview")
        print("6. Add Interview Notes")
        print("7. Add Follow-up")
        print("8. View Alerts")
        print("9. Application Analytics")
        print("10. Weekly Report")
        print("11. Backup Data")
        print("12. Restore Data")
        print("13. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            manager.add_application()

        elif choice == "2":
            manager.view_applications()

        elif choice == "3":
            manager.search_application()

        elif choice == "4":
            manager.update_status()

        elif choice == "5":
            manager.add_interview()

        elif choice == "6":
            manager.add_notes()

        elif choice == "7":
            manager.add_follow_up()

        elif choice == "8":
            manager.show_alerts()

        elif choice == "9":
            manager.show_analytics()

        elif choice == "10":
            manager.weekly_report()

        elif choice == "11":
            manager.backup_data()

        elif choice == "12":
            manager.restore_data()

        elif choice == "13":
            print("Thank you for using CareerTrack!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()
