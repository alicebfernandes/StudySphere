# StudySphere AI

### Intelligent Study Management and AI-Powered Learning

StudySphere AI is a full-stack web application designed to help
college students organize their academic responsibilities, improve their study habits, and access personalized AI-powered learning tools through a centralized platform.

This application was developed as a Computer Science Senior Capstone Project at Central Methodist University.

## Project Information

- Developer: Alice Maria Brites Fernandes
- University: Central Methodist University
- Major: Computer Science
- Project: Senior Capstone
- Year: 2026
- Version: 1.0

## Project Objectives

StudySphere AI was developed to address the challenges students face when managing assignments, study schedules, academic resources, and exam preparation across multiple platforms.

The primary objectives are to:

- Centralize academic organization and study management.
- Provide personalized learning tools.
- Integrate artificial intelligence into the study process.
- Track academic progress.
- Protect user accounts and personal academic records.
- Create an intuitive and accessible user experience.

## Main Features

### Dashboard

- Personalized welcome message.
- Academic overview and assignment statistics.
- Upcoming deadlines.
- Overdue and approaching assignment indicators.

### Assignment Management

- Create, edit, and delete assignments.
- Mark assignments as completed or pending.
- Organize assignments by course and due date.
- Monitor assignment completion.

### Study Planner

- Schedule study sessions.
- Organize sessions by course, topic, date, and duration.
- Edit and delete scheduled sessions.

### Flashcards

- Create personalized flashcards.
- Edit and delete existing flashcards.
- Filter flashcards by course.
- Interactive question-and-answer study mode.
- Shuffle flashcards.
- Mark cards as known or needing review.
- Track progress during a study session.

### AI Quiz Generator

- Generate multiple-choice quizzes using a local AI model.
- Select a topic and difficulty level.
- Request 5, 10, 15, or 20 questions.
- Optionally provide personal study notes.
- Receive automatic scoring and answer explanations.
- Save quiz results and retake previous quizzes.

### AI Study Assistant

The AI Study Assistant provides six learning modes:

- Summarize notes.
- Explain a concept.
- Create a study guide.
- Simplify information.
- Generate practice questions.
- Identify key terms.

Users can also copy and download generated study materials.

### Progress Tracking

- Assignment completion percentage.
- Quiz performance statistics.
- Recent quiz results.
- Scheduled study sessions.
- Total scheduled study time.

### Account Management

- User registration and authentication.
- Personalized academic records.
- Profile information updates.
- Password changes.
- Secure logout.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Relational database management |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive frontend functionality |
| Bootstrap | User interface components |
| Jinja2 | Dynamic HTML templates |
| Ollama | Local AI model execution |
| Gemma 4 (gemma4:e2b) | AI-generated educational content |
| Requests | Communication with the Ollama API |
| Werkzeug | Password hashing and verification |
| Flask-WTF | CSRF protection |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

## Application Architecture

StudySphere AI follows a client-server architecture.

The frontend provides the user interface through HTML, CSS,
JavaScript, Bootstrap, and Jinja2 templates.

The Flask backend handles application routing, authentication,
business logic, database operations, and AI communication.

SQLite stores user accounts, assignments, study sessions,
flashcards, generated quizzes, and quiz results.

Ollama runs the AI model locally and communicates with Flask
through HTTP requests.

```text
User / Web Browser
        |
        v
Frontend Interface
        |
        v
Flask Backend
        |
        +--------------------+
        |                    |
        v                    v
SQLite Database         Ollama API
                             |
                             v
                       Gemma AI Model
```

## Database Structure

The application uses six primary database tables.

| Table | Purpose |
|---|---|
| users | User accounts and hashed passwords |
| assignments | Personalized academic assignments |
| study_sessions | Scheduled study sessions |
| flashcards | User-created study flashcards |
| generated_quizzes | AI-generated quiz content |
| quiz_results | Quiz scores and submitted answers |

Academic records are associated with individual user accounts
through user IDs and foreign key relationships.

The database is automatically initialized when the application
starts if the database does not already exist.

## Security Features

StudySphere AI incorporates several security measures:

- Password hashing using Werkzeug.
- Session-based authentication.
- Protected application routes.
- User-specific database queries.
- Parameterized SQL queries.
- Cross-Site Request Forgery (CSRF) protection.
- Environment-based secret key configuration.
- Case-insensitive email uniqueness.
- Foreign key enforcement.
- Server-side input validation.
- POST-based logout.
- Disabled Flask debug mode by default.
- Sensitive files excluded from version control.

The application is designed for local academic use and has not
undergone a comprehensive production security audit.

## Installation and Setup

### Prerequisites

- Python 3
- Git
- Ollama
- A modern web browser

Visual Studio Code is recommended but not required.

### 1. Clone the Repository

For users who have been granted repository access:

```bash
git clone https://github.com/alicebfernandes/StudySphere.git
cd StudySphere
```

Alternatively, extract the provided project ZIP file and open
the extracted project folder.

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a file named `.env` in the main project directory.

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Add the generated value to the `.env` file:

```text
SECRET_KEY=your_generated_secret_key
```

An `.env.example` file is provided as a configuration reference.

Do not share or commit your actual `.env` file.

### 5. Install and Configure Ollama

Download and install Ollama from:

https://ollama.com/

Download the required AI model:

```bash
ollama pull gemma4:e2b
```

Ensure Ollama is running before using the AI features.

If necessary, start the Ollama service in a separate terminal:

```bash
ollama serve
```

The application communicates with Ollama through:

```text
http://localhost:11434/api/chat
```

### 6. Run the Application

From the main project directory, run:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5001
```

The database will be initialized automatically.

Register a new account to begin using StudySphere AI.

To stop the application, press Ctrl+C in the terminal.

## Testing

The application was tested through incremental development,
manual functionality testing, database verification, and
security-related tests.

The final functionality testing covered:

- Registration and login.
- Dashboard statistics.
- Assignment creation, editing, completion, and deletion.
- Assignment refresh protection.
- Study Planner functionality.
- Flashcards and interactive study mode.
- AI quiz generation.
- Quiz scoring and answer explanations.
- AI Study Assistant functionality.
- Academic progress tracking.
- Settings page accessibility.
- Account data isolation.
- Logout.
- Protected route accessibility.

All 14 final manual functionality checks passed during
development testing.

Additional testing included database initialization,
password hashing, CSRF protection, and account isolation.

## Current Limitations

- AI features require a running local Ollama service.
- AI-generated content may contain inaccuracies and should
  be reviewed by the user.
- AI response times depend on the available hardware.
- Larger AI-generated quizzes may require additional
  generation time or retries.
- Flashcard study ratings are temporary within a study session.
- Study time statistics represent scheduled study time.
- The application is designed for local use rather than
  production-scale deployment.

## Future Improvements

Potential future improvements include:

- Calendar integration and assignment reminders.
- Persistent flashcard study history.
- Spaced repetition algorithms.
- Personalized AI study recommendations.
- Saved AI assistant conversations.
- Expanded automated testing.
- Additional input validation.
- Secure cloud deployment.
- Mobile application support.

## Academic Purpose

StudySphere AI demonstrates the practical application of
computer science concepts, including software development,
database design, web development, artificial intelligence,
cybersecurity, testing, and software project management.

The project was developed as part of the Computer Science
Senior Capstone at Central Methodist University.

## Author

Alice Maria Brites Fernandes

Computer Science Senior Capstone

Central Methodist University

2026# StudySphere AI

### Intelligent Study Management and AI-Powered Learning

StudySphere AI is a full-stack web application designed to help
college students organize their academic responsibilities, improve
their study habits, and access personalized AI-powered learning tools
through a centralized platform.

This application was developed as a Computer Science Senior Capstone
Project at Central Methodist University.

## Project Information

- Developer: Alice Maria Brites Fernandes
- University: Central Methodist University
- Major: Computer Science
- Project: Senior Capstone
- Year: 2026
- Version: 1.0

## Project Objectives

StudySphere AI was developed to address the challenges students face
when managing assignments, study schedules, academic resources, and
exam preparation across multiple platforms.

The primary objectives are to:

- Centralize academic organization and study management.
- Provide personalized learning tools.
- Integrate artificial intelligence into the study process.
- Track academic progress.
- Protect user accounts and personal academic records.
- Create an intuitive and accessible user experience.

## Main Features

### Dashboard

- Personalized welcome message.
- Academic overview and assignment statistics.
- Upcoming deadlines.
- Overdue and approaching assignment indicators.

### Assignment Management

- Create, edit, and delete assignments.
- Mark assignments as completed or pending.
- Organize assignments by course and due date.
- Monitor assignment completion.

### Study Planner

- Schedule study sessions.
- Organize sessions by course, topic, date, and duration.
- Edit and delete scheduled sessions.

### Flashcards

- Create personalized flashcards.
- Edit and delete existing flashcards.
- Filter flashcards by course.
- Interactive question-and-answer study mode.
- Shuffle flashcards.
- Mark cards as known or needing review.
- Track progress during a study session.

### AI Quiz Generator

- Generate multiple-choice quizzes using a local AI model.
- Select a topic and difficulty level.
- Request 5, 10, 15, or 20 questions.
- Optionally provide personal study notes.
- Receive automatic scoring and answer explanations.
- Save quiz results and retake previous quizzes.

### AI Study Assistant

The AI Study Assistant provides six learning modes:

- Summarize notes.
- Explain a concept.
- Create a study guide.
- Simplify information.
- Generate practice questions.
- Identify key terms.

Users can also copy and download generated study materials.

### Progress Tracking

- Assignment completion percentage.
- Quiz performance statistics.
- Recent quiz results.
- Scheduled study sessions.
- Total scheduled study time.

### Account Management

- User registration and authentication.
- Personalized academic records.
- Profile information updates.
- Password changes.
- Secure logout.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| SQLite | Relational database management |
| HTML5 | Web page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Interactive frontend functionality |
| Bootstrap | User interface components |
| Jinja2 | Dynamic HTML templates |
| Ollama | Local AI model execution |
| Gemma 4 (gemma4:e2b) | AI-generated educational content |
| Requests | Communication with the Ollama API |
| Werkzeug | Password hashing and verification |
| Flask-WTF | CSRF protection |
| Python-dotenv | Environment variable management |
| Git and GitHub | Version control |
| Visual Studio Code | Development environment |

## Application Architecture

StudySphere AI follows a client-server architecture.

The frontend provides the user interface through HTML, CSS,
JavaScript, Bootstrap, and Jinja2 templates.

The Flask backend handles application routing, authentication,
business logic, database operations, and AI communication.

SQLite stores user accounts, assignments, study sessions,
flashcards, generated quizzes, and quiz results.

Ollama runs the AI model locally and communicates with Flask
through HTTP requests.

```text
User / Web Browser
        |
        v
Frontend Interface
        |
        v
Flask Backend
        |
        +--------------------+
        |                    |
        v                    v
SQLite Database         Ollama API
                             |
                             v
                       Gemma AI Model
```

## Database Structure

The application uses six primary database tables.

| Table | Purpose |
|---|---|
| users | User accounts and hashed passwords |
| assignments | Personalized academic assignments |
| study_sessions | Scheduled study sessions |
| flashcards | User-created study flashcards |
| generated_quizzes | AI-generated quiz content |
| quiz_results | Quiz scores and submitted answers |

Academic records are associated with individual user accounts
through user IDs and foreign key relationships.

The database is automatically initialized when the application
starts if the database does not already exist.

## Security Features

StudySphere AI incorporates several security measures:

- Password hashing using Werkzeug.
- Session-based authentication.
- Protected application routes.
- User-specific database queries.
- Parameterized SQL queries.
- Cross-Site Request Forgery (CSRF) protection.
- Environment-based secret key configuration.
- Case-insensitive email uniqueness.
- Foreign key enforcement.
- Server-side input validation.
- POST-based logout.
- Disabled Flask debug mode by default.
- Sensitive files excluded from version control.

The application is designed for local academic use and has not
undergone a comprehensive production security audit.

## Installation and Setup

### Prerequisites

- Python 3
- Git
- Ollama
- A modern web browser

Visual Studio Code is recommended but not required.

### 1. Clone the Repository

For users who have been granted repository access:

```bash
git clone https://github.com/alicebfernandes/StudySphere.git
cd StudySphere
```

Alternatively, extract the provided project ZIP file and open
the extracted project folder.

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate the virtual environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Python Dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a file named `.env` in the main project directory.

Generate a secure secret key using:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Add the generated value to the `.env` file:

```text
SECRET_KEY=your_generated_secret_key
```

An `.env.example` file is provided as a configuration reference.

Do not share or commit your actual `.env` file.

### 5. Install and Configure Ollama

Download and install Ollama from:

https://ollama.com/

Download the required AI model:

```bash
ollama pull gemma4:e2b
```

Ensure Ollama is running before using the AI features.

If necessary, start the Ollama service in a separate terminal:

```bash
ollama serve
```

The application communicates with Ollama through:

```text
http://localhost:11434/api/chat
```

### 6. Run the Application

From the main project directory, run:

```bash
python app.py
```

Open the following address in your browser:

```text
http://127.0.0.1:5001
```

The database will be initialized automatically.

Register a new account to begin using StudySphere AI.

To stop the application, press Ctrl+C in the terminal.

## Testing

The application was tested through incremental development,
manual functionality testing, database verification, and
security-related tests.

The final functionality testing covered:

- Registration and login.
- Dashboard statistics.
- Assignment creation, editing, completion, and deletion.
- Assignment refresh protection.
- Study Planner functionality.
- Flashcards and interactive study mode.
- AI quiz generation.
- Quiz scoring and answer explanations.
- AI Study Assistant functionality.
- Academic progress tracking.
- Settings page accessibility.
- Account data isolation.
- Logout.
- Protected route accessibility.

All 14 final manual functionality checks passed during
development testing.

Additional testing included database initialization,
password hashing, CSRF protection, and account isolation.

## Current Limitations

- AI features require a running local Ollama service.
- AI-generated content may contain inaccuracies and should
  be reviewed by the user.
- AI response times depend on the available hardware.
- Larger AI-generated quizzes may require additional
  generation time or retries.
- Flashcard study ratings are temporary within a study session.
- Study time statistics represent scheduled study time.
- The application is designed for local use rather than
  production-scale deployment.

## Future Improvements

Potential future improvements include:

- Calendar integration and assignment reminders.
- Persistent flashcard study history.
- Spaced repetition algorithms.
- Personalized AI study recommendations.
- Saved AI assistant conversations.
- Expanded automated testing.
- Additional input validation.
- Secure cloud deployment.
- Mobile application support.

## Academic Purpose

StudySphere AI demonstrates the practical application of
computer science concepts, including software development,
database design, web development, artificial intelligence,
cybersecurity, testing, and software project management.

The project was developed as part of the Computer Science
Senior Capstone at Central Methodist University.

## Author

Alice Maria Brites Fernandes

Computer Science Senior Capstone

Central Methodist University

2026