 🚀 CareerTrack

💼 Job Application & Interview Management System

A Python-based application to manage job applications, interview schedules, recruiter follow-ups, and career progress in one place.

---

📌 Project Overview

CareerTrack is a menu-driven Job Application and Interview Management System developed using Python and Object-Oriented Programming (OOP).

Managing multiple job applications, interview schedules, and recruiter follow-ups can become challenging during a job search. CareerTrack provides a centralized platform to organize recruitment activities, monitor application statuses, and maintain interview-related information.

The application brings together job application management, interview scheduling, follow-up reminders, application analytics, weekly reports, and data backup and recovery.

✨ Key Features

| Feature | Description |
|---|---|
| 📝 Job Application Management | Add and manage company names, job roles, application types, and application dates. |
| 📊 Application Status Tracking | Track applications through Applied, Assessment, Interview, Selected, and Rejected statuses. |
| 🆔 Unique ID Generation | Generate UUID-based identifiers for individual applications. |
| 📅 Interview Scheduling | Record interview dates and interview rounds. |
| 📒 Interview Notes | Maintain interview questions, preparation notes, and observations. |
| 🔔 Follow-up Management | Set recruiter follow-up dates and view upcoming reminders. |
| 📈 Application Analytics | Analyze application statistics and rejection rates. |
| 📋 Weekly Progress Reports | Review recent application activity and weekly progress. |
| 💾 Data Backup | Export application records into JSON format. |
| ♻️ Data Recovery | Restore application records from previously created backups. |

🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Core application development |
| 🧩 OOP | Application structure and code reusability |
| 📄 CSV | Application data storage |
| 🗃️ JSON | Configuration and backup management |
| 🆔 UUID | Unique application identification |
| 📁 File Handling | Data reading, writing, and persistence |
| ⚠️ Exception Handling | Runtime error management |
| 🕒 Date & Time Module | Interview and follow-up date management |

## 🧠 Object-Oriented Programming Concepts

The application implements all four fundamental OOP principles:

- Encapsulation: Uses private attributes and properties to manage application information.
- Inheritance:Reuses common application functionality through specialized child classes.
- Polymorphism: Implements method overriding to provide application-specific descriptions.
- Abstraction: Uses an abstract parent class to define a common structure for job applications.

 🏗️ Class Architecture

| Class | Responsibility |
|---|---|
| JobApplication | Abstract parent class containing common application attributes and methods. 
| FullTimeApplication | Child class representing full-time job applications. 
| InternshipApplication | Child class representing internship applications. 
| ApplicationManager | Manages application operations and menu functionalities. 

⚙️ Application Modules

CareerTrack provides 13 menu options:

1. ➕ Add Application
2. 📂 View Applications
3. 🔍 Search Application
4. 🔄 Update Application Status
5. 📅 Add Interview
6. 📝 Add Interview Notes
7. 🔔 Add Follow-up
8. 🚨 View Alerts
9. 📊 Application Analytics
10. 📋 Weekly Report
11. 💾 Backup Data
12. ♻️ Restore Data
13. 🚪 Exit

📁 Project Structure

| File | Responsibility |
|---|---|
| `main.py` | Main application logic, classes, and menu operations |
| `applications.csv` | Stores job application records |
| `settings.json` | Stores configuration such as alert days and weekly goals |
| `backup.json` | Stores backup data for recovery |

*Note: Data files are generated automatically by the application when required.*

💾 Data Management

CareerTrack uses file-based data persistence to maintain application records and configuration information.

- 📄 CSV Storage: Maintains job application details in a structured format.
- ⚙️ JSON Configuration: Stores application settings.
- 🔐 JSON Backup: Supports backup and restoration of application records.
- 🆔 UUID Identification: Provides a separate identifier for each application record.

 🚀 Getting Started

📋 Prerequisites

- Python 3.x
- Git
- Visual Studio Code or any Python-supported IDE

 📥 Installation

1. Clone the repository from GitHub.
2. Open the project folder in your preferred IDE.
3. Run the `main.py` file using Python.
4. Select an option from the main menu to start managing applications.

🔗 GitHub Repository: [CareerTrack – Job Application and Interview Management System](https://github.com/Heus143/careertrack-job-application-system)

📦 Dependencies:No external Python packages are required. The current implementation uses Python standard library modules.

 🎯 Project Outcomes

- Developed a functional console-based application with 13 menu options.
- Applied all four fundamental OOP principles in a practical project.
- Implemented an abstract parent class and two specialized child classes.
- Integrated CSV and JSON for data storage, configuration, backup, and recovery.
- Developed application tracking, interview management, reminders, and reporting features.
- Gained practical experience in Python programming, OOP, and file handling.

🔮 Future Enhancements

- 🌐 Develop a web-based interface for improved accessibility.
- 📧 Integrate email notifications for interview and follow-up reminders.
- 📊 Introduce graphical dashboards for application analytics.
- 🤖 Implement job description analysis and skill-gap identification.

 👨‍💻 Author

Divvela Hemanth Kumar


⭐ **CareerTrack**

Organize Your Applications. Track Your Progress. Manage Your Career.

Built with 🐍 Python | Developed as a Practical OOP Project
