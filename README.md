# Task 4 – Build a Version-Controlled DevOps Project with Git

**DevOps Internship – Elevate Labs**

**Intern:** Dhilip C

## Objective

Manage a DevOps project using Git best practices, meaningful commits, branching, pull requests and version tags.

## Tools Used

- Git and GitHub
- Python
- Flask
- Psutil
- VS Code

## Sample Application

ServerWatch is a Python-based system monitoring dashboard that displays CPU usage, memory usage, disk usage, running processes, operating system and CPU cores.

## Branching Strategy

| Branch | Purpose |
|---|---|
| main | Stable release |
| dev | Development and integration |
| feature/system-monitoring | Feature development |

## Git Workflow

```mermaid
flowchart TD
    A[main] --> B[dev]
    B --> C[feature/system-monitoring]
    C --> D[Feature Development]
    D --> E[Pull Request 1]
    E --> F[dev]
    F --> G[Pull Request 2]
    G --> H[main]
    H --> I[Release v1.0.0]
```

## Implementation Steps

1. Initialized a local Git repository.
2. Created a GitHub repository.
3. Created main, dev and feature branches.
4. Implemented system monitoring in a feature branch.
5. Used meaningful Git commit messages.
6. Integrated changes using pull requests.
7. Used .gitignore to exclude unnecessary files.
8. Created Git tags for version management.
9. Documented the development workflow using Markdown.

## Run Locally

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Application URL: http://127.0.0.1:3003

## Version History

| Version | Description |
|---|---|
| v0.1.0 | Initial Flask application |
| v1.0.0 | System monitoring dashboard |

## Screenshots

### Application Dashboard

![Application](screenshots/live-dashboard.png)

### Git Branches

![Branches](screenshots/git-branches.png)

### Commit History

![Commits](screenshots/git-commits.png)

### Pull Requests

![Pull Requests](screenshots/pull-requests.png)

### Version Tags

![Tags](screenshots/git-tags.png)

### Git Ignore

![Git Ignore](screenshots/git-ignore.png)

## Key Learnings

- Git version control.
- Branch creation and management.
- Pull request workflow.
- Meaningful commits.
- Git tags and release management.
- Git ignore configuration.
- Markdown documentation.

## Conclusion

Successfully demonstrated a structured Git development workflow using a Python-based DevOps application.

## Author

Dhilip C

DevOps Intern – Elevate Labs

GitHub: https://github.com/Dhilip1105