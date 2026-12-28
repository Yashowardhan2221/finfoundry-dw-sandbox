1. What is the difference between git merge and git rebase?

Both commands combine changes from different branches, but they work differently.

git merge
Combines changes from two branches.
Preserves the original commit history.
Usually creates a new merge commit.
Does not rewrite existing commits.

Example:

git checkout main
git merge feature
git rebase
Moves commits from one branch onto another branch.
Creates a cleaner, linear commit history.
Rewrites commit history by creating new commits.
Is useful for updating a feature branch before merging.

Example:

git checkout feature
git rebase main
Key difference
Git Merge	Git Rebase
Preserves commit history	Rewrites commit history
Usually creates a merge commit	Creates a linear history
Safer for shared branches	Best for local feature branches
Shows branch history	Makes history easier to read

Important: Avoid rebasing commits that other developers are already using.

In simple words:

Merge: Combines branches while preserving their history.
Rebase: Reorganizes commits to create a cleaner history.
2. Why does the project make main protected?

The main branch is protected because it usually contains the stable, production-ready version of the project.

Main reasons
Prevent accidental changes: Developers cannot directly push unauthorized changes to main.
Ensure code quality: Changes must go through a pull request (PR) and code review.
Prevent bugs: Automated tests and CI/CD checks can be required before merging.
Improve security: Only authorized developers can approve or merge changes.
Maintain stability: Prevents accidental deletion or force-pushing that could damage the branch history.
Example workflow
git checkout -b feature-login
 
# Make changes
git add .
git commit -m "Add login feature"
 
git push origin feature-login

Then:

Create a pull request.
Request code review.
Run automated tests.
Merge into main after approval.

In simple words:

The main branch is protected to prevent accidental changes, maintain code quality, and ensure that only reviewed and tested code is merged.

3. What would you do if you accidentally committed a password?

If I accidentally committed a password, I would immediately take the following steps.

Step 1: Revoke or rotate the password

The first priority is to invalidate the exposed password, because it may already have been compromised.

For example:

Change the database password.
Revoke exposed API keys.
Update the credentials wherever they are used.
Step 2: Remove the password from the code

Remove the hardcoded password.

Before:

DB_PASSWORD = "mypassword123"

After:

import os
 
DB_PASSWORD = os.environ["DB_PASSWORD"]

Store the password in an environment variable or a secret manager such as Azure Key Vault.

Step 3: Remove the password from Git history

Simply deleting the password from the latest file is not enough because it remains in previous commits.

Use a tool such as git-filter-repo to remove sensitive information from Git history.

If the repository is shared, coordinate with the team before rewriting history or force-pushing.

Step 4: Prevent future mistakes

Add sensitive files to .gitignore.

Example:

.env
.env.local
secrets.json

Use secret-scanning tools such as:

GitHub Secret Scanning
Gitleaks
GitGuardian
Step 5: Notify the team

If the password was pushed to a remote repository:

Inform the team or security team.
Check whether the exposed credential was used.
Review relevant access logs.
Update affected services.
