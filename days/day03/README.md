Azure SQL & Key Vault: Simple Notes 📘
1. Azure SQL Logical Server vs Database
• Logical Server: A container that manages databases.
• Database: Stores actual data in tables.
• Example:
• Server = School 🏫
• Database = Classroom
• Tables = Student records
✅ Remember: One logical server can contain multiple databases.
2. Serverless Compute & Auto-Pause
• Serverless: Azure automatically adjusts computing power based on usage.
• Auto-pause: Database pauses when nobody is using it.
• Auto-resume: Database starts again when needed.
• Benefit: Saves money.
✅ Example: If you don't use your database for 1 hour, it can automatically pause.
3. Firewall Rules 🔒
• Firewall controls who can connect to the database.
• You allow specific IP addresses.
• Other IP addresses are blocked.
✅ Example: Only your laptop's IP address can connect.
4. Microsoft Entra Admin 👤
• Controls identity-based administration of Azure SQL.
• Allows users to sign in using Microsoft Entra ID.
• Helps manage database access securely.
✅ Example: Log in using your company account instead of a SQL password.
5. Managed Identity
• Gives an Azure application its own identity.
• Allows it to access other Azure services.
• No need to store passwords in code.
✅ Example: An Azure app connects to Azure SQL without storing a database password.
6. Azure SQL Database Free Offer 🆓
Microsoft provides free monthly allowances for eligible databases.
• 100,000 vCore-seconds of compute.
• 32 GB database storage.
• 32 GB backup storage.
• Up to 10 free databases per subscription.
✅ Important: Choose the option to pause at the free limit to avoid database overage charges. Other Azure services may still cost money.
📖 Official Microsoft Documentation
7. Azure Key Vault 🔐
• A secure locker for sensitive information.
• Stores passwords, API keys, and certificates.
• Keeps secrets out of application code.
✅ Example: Store your application's API password in Key Vault instead of writing it in code.
📖 Official Microsoft Documentation
8. RBAC Permission Model
RBAC = Role-Based Access Control
• Decides who can access what.
• Different users receive different permissions.
✅ Example:
• Admin → Can manage secrets.
• Reader → Can view information based on assigned permissions.
9. Key Vault Secrets User Role
• A special Azure RBAC role.
• Allows users or applications to read secret values.
• Does not allow them to create or delete secrets.
✅ Example: An application can read an API key stored in Key Vault.

⭐ Quick Revision Table
Topic	Remember
Logical Server	Container for databases
Database	Stores data
Serverless	Automatically adjusts computing power
Auto-pause	Stops compute when idle
Firewall	Controls network access
Entra Admin	Identity-based SQL administration
Managed Identity	Access without stored passwords
SQL Free Offer	Free monthly allowances
Key Vault	Secure locker for secrets
RBAC	Controls permissions
Secrets User	Reads secret values
Easy memory trick:
• SQL Database = Store data 📁
• Firewall = Security guard 🛡️
• Entra ID = Identity card 🪪
• Managed Identity = App's identity card
• Key Vault = Password locker 🔐
• RBAC = Permission system ✅

10.Question from the Day 03 : 
1. What happens when someone queries a paused serverless database?
When someone queries a paused Azure SQL Serverless database:
• The database automatically starts resuming.
• The first query experiences a delay while the database becomes available.
• The initial connection attempt may fail or time out, so the application should implement retry logic.
• Once resumed, the database processes queries normally.
• If the database remains inactive for the configured auto-pause period, it pauses again to save compute costs.
Key point: The database automatically resumes when accessed, but the first query may require a retry.
2. Why must the GDS API key live in Key Vault and not in the notebook?
The GDS API key should be stored in Azure Key Vault because:
• Security: Prevents exposing sensitive credentials in notebook code.
• Access control: Only authorized identities can retrieve the key.
• Secret management: Keys can be updated or rotated without modifying notebook code.
• Auditability: Access to secrets can be monitored.
• Leak prevention: Reduces the risk of accidentally exposing keys through Git repositories, shared notebooks, or logs.
Key point: Key Vault protects the API key by separating sensitive credentials from application code.
3. What does a system-assigned managed identity give the SQL server?
A system-assigned managed identity gives the Azure SQL logical server its own identity in Microsoft Entra ID.
This allows the SQL server to:
• Authenticate securely to supported Azure services without storing passwords.
• Access Azure Key Vault when the necessary permissions are granted.
• Use Microsoft Entra authentication for supported operations.
• Avoid hardcoded credentials, reducing security risks.
• Manage credentials automatically, because Azure handles the identity's lifecycle.
The identity is tied to the SQL server and is deleted when the server is deleted.
Key point: A system-assigned managed identity allows Azure SQL to authenticate securely to other Azure resources without managing passwords or secrets


Video that I watched today : 

Azure SQL Database Explained in Hindi | Complete Beginner Guide + Practical


How to Enable Entra ID Authentication in an Existing Azure SQL Server (with SQL auth) | Entra Login


