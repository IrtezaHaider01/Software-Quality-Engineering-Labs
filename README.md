# Software Quality Engineering – Lab Submissions

This repository contains all completed Software Quality Engineering (SQE) laboratory work, organized according to the semester submission guidelines using Selenium WebDriver with Python.

## Student & Course Information

- **Course Name:** Software Quality Engineering
- **Student Name:** Irteza Haider
- **Registration Number:** BSE-24F-654
- **Semester & Section:** 5th Semester
- **Lab Instructor:** Hassan Raza ([@Hassan-Raza0](https://github.com/Hassan-Raza0))

## Repository Structure

```text
Software-Quality-Engineering-Labs/
├── README.md
├── Lab-01/
│   ├── Tasks/
│   │   ├── Task-01/
│   │   ├── Task-02/
│   │   ├── Task-03/
│   │   └── Task-04/
│   └── Output/
│       ├── screenshots/
│       └── results/
├── Lab-02/
├── Lab-03/
├── Lab-04/
├── Lab-05/
├── Lab-06/
└── Lab-07/
```

## Completed Labs

| Lab | Topic | Tasks Included | Description |
| --- | --- | --- | --- |
| **Lab-01** | Browser Automation & Navigation | `Task-01` – `Task-04` (`lab01_exercise_03.py` – `lab01_exercise_06.py`) | Opening multiple websites in Chrome, navigating browser history (`back`, `forward`), verifying page refresh, and running a complete navigation test. |
| **Lab-02** | Web Element Locators | `Task-01` – `Task-04` (`lab02_exercise_03.py` – `lab02_exercise_06.py`) | Counting links on Wikipedia by tag name, locating login fields using ID, Name, CSS Selector, and XPath, finding text inputs with CSS selectors, and locating table cells via XPath. |
| **Lab-03** | Form Controls & Interactions | `Task-01` – `Task-04` (`lab03_exercise_03.py` – `lab03_exercise_06.py`) | Filling and verifying a registration form, verifying checkbox toggle states, testing radio button selection, and selecting dropdown options by text, index, and value. |
| **Lab-04** | Alerts & Dialog Handling | `Task-01` – `Task-04` (`lab04_exercise_01.py` – `lab04_exercise_03.py`, `lab04_task.py`) | Handling simple alerts, confirm dialogs (dismissal and result verification), prompt dialogs with text input, and combining all three alert types. |
| **Lab-05** | Synchronization & Waits | `Task-01` – `Task-04` (`lab05_exercise_01.py`, `lab05_exercise_02.py`, `lab05_task_01.py`, `lab05_task_02.py`) | Using implicit wait, explicit wait (`WebDriverWait` and `expected_conditions`), interacting with dynamically enabled/visible buttons, and comparing implicit vs. explicit wait timings. |
| **Lab-06** | Screenshots & Failure Evidence | `Task-01` – `Task-03` (`Lab06_Task16_three_website_screenshots.py`, `Lab06_Task17_header_screenshot.py`, `Lab06_Task18_timestamped_screenshot_on_failure.py`) | Capturing full-page screenshots across multiple websites, saving element-specific header screenshots, and capturing timestamped screenshots automatically on `unittest` test failures/errors. |
| **Lab-07** | Form Validation & Negative Testing | `Task-01` – `Task-03` (`Lab07_Task19_required_fields_empty.py`, `Lab07_Task20_phone_number_validation.py`, `Lab07_Task21_password_confirmation_template.py`) | Verifying HTML5 required field validation messages on empty submission, testing phone number input validation behavior, and providing a reusable password mismatch confirmation test template. |
