# CI/CD Reflection

The lint stage protects the project from formatting problems, style issues, and avoidable code-quality mistakes before the code is merged. The test stage protects the application behavior by confirming that important API endpoints still return the expected status codes and responses. The deploy stage represents the release step, and it should only run after quality checks pass because deploying before testing could release broken code to users.

The order matters because linting and tests are safety gates. If deployment ran before the test job, a faulty API change could reach production even though the automated checks would have caught it moments later. To make this pipeline closer to a real production setup, I would add Docker image building, secret-based deployment to a hosting service, environment-specific configuration, and branch protection rules that require the CI workflow to pass before merging into `main`.
