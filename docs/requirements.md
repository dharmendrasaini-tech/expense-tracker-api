# Personal Expense Tracker API
## Business Requirements Specification

| Project information | Details |
|---|---|
| Project ID | PORT-001 |
| Project name | Personal Expense Tracker API |
| Project category | Self-made Portfolio Project |
| Repository name | `expense-tracker-api` |
| Competency level | Level 01 — Backend Fundamentals |
| Difficulty | Beginner |
| Status | Ready for independent development |

**Requirements source:** Simulated client business brief provided by ChatGPT.

**Project objective:** Independently analyse, design, implement, test and deliver a backend application based on the supplied business requirements.

## 1. Business background

Individuals incur various expenses throughout their daily lives, including groceries, transportation, food, healthcare, shopping, utility bills and entertainment.

Manually recording these expenses using notebooks or spreadsheets can make it difficult to maintain accurate records, retrieve specific expenses and understand overall spending patterns.

The client requires a simple personal expense management application to organize and monitor daily expenditure.

## 2. Problem statement

The client currently lacks an organized and reliable system for managing personal expenses.

The objective is to develop a backend application that allows the client to record, retrieve, modify, categorize and remove personal expenses while maintaining data accuracy and providing basic spending summaries.

The application should expose its functionality through a REST API and handle invalid operations appropriately.

## 3. Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The client must be able to record a new expense. |
| FR-02 | The client must be able to retrieve all recorded expenses. |
| FR-03 | The client must be able to retrieve a specific expense. |
| FR-04 | The client must be able to modify an existing expense. |
| FR-05 | The client must be able to delete an existing expense. |
| FR-06 | The client must be able to categorize expenses. |
| FR-07 | The client must be able to filter expenses by category. |
| FR-08 | The client must be able to determine the total amount spent across all recorded expenses. |
| FR-09 | The client must be able to determine the total amount spent within a particular category. |

## 4. Business rules

| ID | Business rule |
|---|---|
| BR-01 | Every expense must have a unique identifier. |
| BR-02 | Every expense must have a meaningful, nonempty title. |
| BR-03 | Every expense amount must be greater than zero. |
| BR-04 | All monetary amounts must be expressed in Indian Rupees (INR). |
| BR-05 | Monetary amounts must support a maximum of two decimal places. |
| BR-06 | Every expense must belong to a valid category. |
| BR-07 | Additional expense notes are optional. |
| BR-08 | Invalid operations must not modify existing expense records. |
| BR-09 | Spending summaries must reflect the current expense records accurately. |
| BR-10 | Requests involving nonexistent expenses must be handled appropriately. |
| BR-11 | Expenses must remain available throughout the application's runtime. |
| BR-12 | Loss of expense records after an application restart is acceptable for this release. |

### Supported expense categories

The client requires the following predefined categories:

| Category | Example |
|---|---|
| Food | Restaurant meals |
| Groceries | Household groceries |
| Transportation | Fuel and public transport |
| Healthcare | Medicines |
| Shopping | Clothing and accessories |
| Utilities | Electricity and water bills |
| Entertainment | Cinema tickets |
| Other | Miscellaneous expenses |

## 5. Business scenarios

**BS-01 — Record an expense**

I purchased groceries for ₹850.50 and want to record this expenditure.

**BS-02 — Retrieve expenses**

I want to view all expenses that I have recorded.

**BS-03 — Correct an expense**

I accidentally recorded a restaurant bill as ₹1,500 instead of ₹150. I want to correct the amount.

**BS-04 — Filter expenses**

I want to view only my transportation expenses.

**BS-05 — Delete an expense**

I accidentally recorded the same purchase twice. I want to remove one of the records.

**BS-06 — Review total expenditure**

I have recorded expenses of ₹500, ₹250 and ₹150. My total expenditure should be ₹900.

**BS-07 — Review category expenditure**

I have spent ₹200 on food, ₹300 on food and ₹150 on transportation. My total food expenditure should be ₹500.

**BS-08 — Handle invalid information**

I accidentally enter a negative expense amount. The application must reject the operation without affecting my existing records.

## 6. Non-functional requirements

| ID | Requirement |
|---|---|
| NFR-01 | The application must expose its functionality through a REST API. |
| NFR-02 | Invalid client requests must be handled appropriately. |
| NFR-03 | The source code must be readable and maintainable. |
| NFR-04 | Application behaviour must be verified through automated tests. |
| NFR-05 | The application must include documentation explaining its installation and usage. |
| NFR-06 | The project must be maintained using Git version control. |

## 7. Technical competency boundary

The project is restricted to competencies covered in **Level 01 — Backend Fundamentals**.

### Within scope

- Python
- FastAPI
- REST APIs
- CRUD operations
- Pydantic
- Data validation
- Modular routing
- Repository layer
- In-memory storage
- HTTP error handling
- Pytest
- HTTPX
- Unit testing
- Integration testing
- Git and GitHub
- Documentation

### Outside scope

- Persistent storage
- SQL and PostgreSQL
- SQLAlchemy
- Alembic
- Service layer as a requirement
- Database transactions
- Authentication
- Authorization
- Concurrency management
- Redis and caching
- External API integrations
- Background jobs
- Docker
- Cloud deployment
- Frontend development
- CI/CD pipelines
- Date-range filtering
- Date-based expenditure summaries

## 8. Business acceptance criteria

To be verified during final client acceptance review.

- [ ] AC-01 — Expenses can be created successfully.
- [ ] AC-02 — Recorded expenses can be retrieved.
- [ ] AC-03 — Individual expenses can be retrieved.
- [ ] AC-04 — Existing expenses can be modified.
- [ ] AC-05 — Existing expenses can be deleted.
- [ ] AC-06 — Expenses can be filtered by category.
- [ ] AC-07 — Total expenditure is calculated accurately.
- [ ] AC-08 — Category-specific expenditure is calculated accurately.
- [ ] AC-09 — Invalid expense information is rejected.
- [ ] AC-10 — Nonexistent expenses are handled appropriately.
- [ ] AC-11 — Invalid operations preserve existing records.
- [ ] AC-12 — Spending summaries reflect modifications and deletions.

## 9. Expected deliverables

| ID | Deliverable |
|---|---|
| D-01 | Independently analysed requirements |
| D-02 | Independently designed backend application |
| D-03 | Working REST API |
| D-04 | Automated test suite |
| D-05 | Project documentation |
| D-06 | Meaningful Git commit history |
| D-07 | Completed public GitHub repository |
