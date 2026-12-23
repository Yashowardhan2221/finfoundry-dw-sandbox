1. Create the resource group
In the Azure portal:
	1. Search for Resource groups.
	2. Select Create.
	3. Enter:
		○ Name: rg-ffdw-sandbox
		○ Region: Same Azure region as your Microsoft Fabric trial
		○ Subscription: Your sandbox subscription
	4. Under Tags, add:
	Name	Value
	project	FinFoundryDW
	owner	Your name
	5. Select Review + create, then Create.
	
2. Configure Microsoft Entra ID
Open Microsoft Entra ID → Groups → New group.
Create these security groups:
Group name	Purpose
sg-ffdw-dataengineers	Data engineering
sg-ffdw-analysts	Data analysis
sg-ffdw-sales	Sales
Next, go to Entra ID → Users → New user.
Create:
	• analyst1
	• salesrep1
Assign group memberships:
	• analyst1 → sg-ffdw-analysts
	• salesrep1 → sg-ffdw-sales
Use your tenant's verified domain for each user's full sign-in name.
3. Assign Reader access
	1. Open rg-ffdw-sandbox.
	2. Select Access control (IAM).
	3. Select Add role assignment.
	4. Choose Reader.
	5. Select sg-ffdw-analysts.
	6. Complete the assignment.
Verify access:
Sign in as analyst1 using a separate browser session.
Confirm that the user can:
	• View the resource group.
	• View its resources.
	• Not modify or delete the resource group.
Note that permissions inherited from other scopes can affect this test.
4. Install and verify Azure CLI
Follow the official Azure CLI installation guide. [learn.microsoft.com]
Run:
az login
 
az account show
 
az group list -o table
 
az role assignment list \
  -g rg-ffdw-sandbox \
  -o table


5.Video that I have watched today as I don’t have the access to use these services :

13. Create and Manage Users and Groups in Microsoft Azure | Step-by-Step Tutorial




6. How to Create and Manage a Resource Group in Azure Portal | Step-by-Step Tutorial




Q1. If someone is Contributor on a resource group, can they grant access to others? Why or why not?
Answer:
No, a Contributor cannot grant access to other users.
In Azure, we use Role-Based Access Control (RBAC) to control what users can do with resources.
There are three common Azure roles:
	1. Owner: Has full access to manage resources. An Owner can create, read, update, and delete resources. They can also grant or remove access for other users.
	2. Contributor: Can create, read, update, and delete resources. However, a Contributor cannot assign roles or grant access to other users.
	3. Reader: Can only view resources. A Reader cannot create, update, or delete resources.
Example:
In our FinFoundryDW project:
	• Owner can manage resources and assign permissions.
	• Contributor can create and manage resources.
	• Reader can only view resources.
Conclusion: A Contributor cannot grant access because the Contributor role does not have permission to manage RBAC role assignments.

Q2. Why does the project prefer groups over individual role assignments?
Answer:
Our project prefers security groups because they make access management easier, more secure, and more organized.
Instead of assigning permissions to every user individually, we create groups and assign permissions to those groups.
Users who belong to a group receive the permissions assigned to that group.
Example:
In our FinFoundryDW project, we created three security groups:
	1. sg-ffdw-dataengineers
	2. sg-ffdw-analysts
	3. sg-ffdw-sales
Suppose we have 10 analysts.
Without groups, we need to assign the Reader role to all 10 analysts individually.
With groups, we assign the Reader role only once to sg-ffdw-analysts.
Then we add all 10 analysts to that group.
All group members receive Reader permissions through their group membership.
Benefits of using groups:
	1. Easy management: We can manage many users together.
	2. Better security: We can give users only the permissions they need.
	3. Saves time: We don't need to assign roles to every user individually.
	4. Easy onboarding: When a new employee joins, we add them to the correct group.
	5. Easy offboarding: When an employee leaves, we remove them from the group.
Conclusion: Groups make permission management easier, save time, and help maintain security.

Q3. Where would you look to see what your sandbox has cost so far?
Answer:
We can check our Azure sandbox costs using Cost Management in the Azure portal.
Azure Cost Management helps us monitor how much money we are spending on Azure resources.
Steps to check the cost:
Step 1: Open the Azure portal.
Step 2: Search for Cost Management + Billing.
Step 3: Open Cost Management → Cost analysis.
Step 4: Select your Azure subscription.
Step 5: Filter by resource group:
rg-ffdw-sandbox
Step 6: Select the date range, such as This month.
Now we can see:
	• Total Azure cost so far.
	• Which resources are generating costs.
	• Daily or monthly spending.
	• Cost breakdown by service.
Example:
Suppose our sandbox contains:
	• Azure Storage
	• Azure SQL Database
	• Azure Virtual Machines
Cost Analysis can show how much each service has cost.

Conclusion : Today I understood how azure hierachy is divided into different stages , I understood WHAT is RBAC (Azure Role Based Access Control ) . How it is divided into Owner , Contributor , Reader and there different category how they work and what they do .

 Then I started with Microsoft Entra Security Group , I Understood why creating groups help much instead of indivigual work 

. And then I did the last topic in theory that was three way to manage microsoft azure (AZ-900) : Azure Portal the main dasboard or the main page we can use service using clicking . Azure Command Line Interface how it helps to minimise work of creating mutliple same task using text or coding that saves time and last part infrastructure as a code (Iac) in a file we write all the needs what we want to do and we get the result as per the files or the steps we have written .
