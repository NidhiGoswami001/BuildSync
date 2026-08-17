# BuildSync

BuildSync is an AI-powered construction site management system designed to help manage construction projects, workers, tasks, materials, attendance, daily progress, and reports.

## Features

- Project management and tracking
- Worker management and assignment
- Worker attendance tracking
- Task creation, assignment, review, and tracking
- Daily construction progress logging
- Materials and expense management
- Project reports and exports
- Role-based access and authentication
- AI-powered project predictions
- Project delay probability prediction
- Remaining completion-days prediction
- Project risk prediction
- AI-generated project recommendations

## AI / Machine Learning

BuildSync includes a machine-learning module for construction project analysis. The system uses trained models to provide predictions related to:

- Delay probability
- Remaining project duration
- Project risk
- AI recommendations

The repository includes the model-training code, while trained model artifacts and large datasets are excluded from the public repository to keep it lightweight.

## Tech Stack

### Backend
- Python
- Django
- Django REST Framework
- JWT Authentication

### Frontend
- React.js
- Vite
- JavaScript
- Tailwind CSS
- Axios
- Recharts
- Framer Motion

### Machine Learning
- Python
- Scikit-learn
- Pandas
- NumPy
- Joblib

## Project Structure

```text
BuildSyncAI/
├── backend/
│   ├── ai_engine/
│   ├── attendance/
│   ├── dailylogs/
│   ├── materials/
│   ├── projects/
│   ├── reports/
│   ├── tasks/
│   ├── users/
│   ├── workers/
│   └── manage.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
│
└── task.md
