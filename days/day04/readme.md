1. What is the difference between git merge and git rebase?

Both are used to combine changes from different branches.

Git Merge:

Combines changes from two branches.
Keeps the original commit history.
Usually creates a new merge commit.

Git Rebase:

Moves your branch changes on top of another branch.
Makes commit history clean and straight.
Rewrites commits.

Example:

Git Merge:

git checkout main
git merge feature

Git Rebase:

git checkout feature
git rebase main

Simple answer to remember:

Merge combines branches and keeps history. Rebase combines changes and makes history cleaner.

2. Why does the project make main protected?

The main branch contains the main working code of the project.

We protect it because:

Nobody should accidentally change the main code.
Developers should create a pull request before merging.
Other developers can review the code.
Tests should pass before merging.
It keeps the project safe and stable.

Simple example:

If I want to add a login feature:

Create a new branch.
Write my code.
Push my branch.
Create a pull request.
After review and approval, merge into main.

Simple answer to remember:

We protect main to avoid accidental changes and make sure only reviewed and tested code is added.

3. What would you do if you accidentally committed a password?

If I accidentally commit a password, I will:

Step 1: Change the password

Immediately change or revoke the password because someone might have seen it.

Step 2: Remove the password from code

Instead of writing:

password = "12345"

Use:

import os
password = os.environ["DB_PASSWORD"]

Step 3: Remove it from Git history

Removing it from the code is not enough because Git saves old commits.

I would use git-filter-repo to remove it from history, coordinating with my team if the code was shared.

Step 4: Prevent it from happening again

Add secret files to .gitignore:

.env
secrets.json
 

This prevents new, untracked secret files from being committed.

Step 5: Inform the team

If the password was pushed to GitHub, inform the team and check for unauthorized access.

Simple answer to remember:

If I accidentally commit a password, I will immediately change it, remove it from the code and Git history, inform my team, and use .gitignore to prevent future mistakes.
