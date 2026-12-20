The review should check the following things about the code:
Encapsulation
Cohesion
Single Responsibility Principle
Low Coupling
Dependency Inversion / Program to an Interface
Dependency Injection
DRY (Don't Repeat Yourself)
Rule of Three
Duplication Is Cheaper Than the Wrong Abstraction
Testability
Clarity
Simplicity (KISS / YAGNI)
Composition Over Inheritance
Layered Dependency Rules
Code Smells
Refactoring
test coverage and quality
information security, e.g., whether the application is running with the `debug=True` setting, whether there are hard-coded secrets in the code, and whether user input is validated


Workflow and report format:

The review covers the entire project and must not be limited to a Git diff, i.e., the most recent changes
The agent first compiles a list of all source code and test files in the project and goes through each one
The agent performs the review personally and does not delegate it to a sub-agent
The agent does not modify any files during the review
Each aspect is addressed in its own section, and if there are no comments regarding a particular aspect, this is stated in the general section
