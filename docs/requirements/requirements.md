# Requirements

## Functional Requirements

### FR-1: View applications

#### Description:

The system shall display all job applications stored in the database.

#### Acceptance Criteria:

- User can access the home page.
- All applications are shown in a table.
- Company, Position, and Status are displayed.

### FR-2: Add application

#### Description:

The system shall allow users to create a new job application record.

#### InputFields:

- Company
- Position
- Status

#### Acceptance Criteria:

- User can access an add application form.
- User can submit the form.
- The new application is saved to the database.
- The application appears in the application list.

### FR-3: Delete application

#### Description:

The system shall allow users to remove an existing application.

#### Acceptance Criteria:

- A delete button is displayed for each application.
- Clicking the delete button removes the application from the database.
- The application is removed from the application list.
- The user is redirected to the home page.

### FR-5: Validate Required Fields

#### Description:

The system shall ensure required fields are provided before saving an application.

#### Required Fields:

- Company
- Position
- Status

#### Acceptance Criteria:

- Empty fields cannot be submitted.
- The user receives a validation message if a required field is missing.

## Non-functional Requirements
