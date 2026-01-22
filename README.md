NAME: OLAROTIMI DANIEL OLUWASEUN
MATRIC: 24/15179
COURSE: SEN 201
Software Development Life Cycle (SDLC)
1. Requirement Analysis
The goal was to create a system that reduces manual errors in grading.
Functional Requirements: The system must accept a student's name, matriculation number, and numerical score.
Business Logic: Grades must be assigned based on specific thresholds (e.g., 70+ is an 'A').
2. Planning
In this phase, we decided to use Object-Oriented Programming (OOP). This allows the student data and the grading logic to be encapsulated within a single class, making the code modular and easy to scale.
3. Design
We designed a class named StudentResultManagementSystem.
Attributes: name, matric_number, and score.
Methods: * calculate_grade(): A conditional logic function to determine the letter grade.
display_result(): A method to format and print the output to the console.
4. Implementation (Development)
The system was implemented using Python. The logic follows a strict conditional flow (if-elif-else) to ensure every possible score is accounted for.
5. Testing
The code was tested using various test cases:
Edge Case: A score of 70 (Result: A).
Fail Case: A score of 44 (Result: F).
Standard Case: A score of 75 (Result: A).
6. Deployment & Maintenance
The project is pushed to a GitHub repository for version control. Maintenance involves updating the calculate_grade method if university grading policies change.
