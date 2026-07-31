# AI_NOTES.md

# AI Usage Notes

This project was developed with the assistance of AI tools (ChatGPT) as a coding assistant. AI was used to speed up development, generate code templates, and help debug issues. All generated code was reviewed, tested, and modified before being included in the final project.

---

## 1. AI-Generated vs. Self-Written Code

### AI-Assisted Components
- Initial Streamlit dashboard structure.
- Sidebar filter implementation.
- KPI cards (Total Income, Total Expense, Savings, Transactions).
- Data visualization using Matplotlib and Plotly.
- Smart Insights section.
- Add Expense feature.
- Delete Expense feature.
- README.md template.
- GitHub project documentation.

### Written/Modified by Me
- Project organization and file structure.
- Integration of all dashboard components.
- Dataset preparation and formatting.
- Testing of filtering logic.
- UI adjustments and layout improvements.
- Configuration of project files (requirements.txt, .gitignore, GitHub repository).
- Final debugging and validation.

---

## 2. Validation, Testing, and Changes

The AI-generated code was reviewed and modified after testing.

Changes made include:

- Fixed crashes caused by empty datasets (`IndexError`).
- Fixed filter logic to correctly display dashboard metrics.
- Changed the dashboard so KPIs are always visible, even when no filters are selected.
- Added informative messages when no filters are selected.
- Fixed date parsing issues while loading CSV data.
- Improved chart layout and responsiveness.
- Added confirmation before deleting expenses.
- Tested Add Expense and Delete Expense functionality to ensure the CSV updates correctly.
- Verified charts and metrics update after adding or deleting records.

---

## 3. AI Suggestions Not Used

Some AI suggestions were intentionally not implemented:

- Replacing CSV storage with SQLite.
  - Reason: The assignment requirements were fully satisfied using CSV, keeping the project simpler.

- Adding user authentication.
  - Reason: Outside the scope of the assignment.

- Deploying the application to the cloud during development.
  - Reason: Focus was placed on completing the required functionality first.

- Adding advanced analytics (budget prediction, AI recommendations).
  - Reason: Not required for the current version of the project.

---

## Summary

AI was used as a development assistant rather than a replacement for programming. All generated code was reviewed, tested, integrated, and modified where necessary to ensure correctness and meet the project requirements.