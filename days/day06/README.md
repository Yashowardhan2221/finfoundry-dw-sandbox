# Day 06: Microsoft Fabric Mirroring

## 1. What is Mirroring?

Mirroring automatically copies data from a source database into Microsoft Fabric and keeps it updated.

- **Source:** Azure SQL Database
- **Destination:** Microsoft Fabric OneLake
- **Storage format:** Delta tables

For example, if an Azure SQL table contains a merchant whose status changes from `Active` to `Inactive`, Fabric Mirroring replicates that change to Fabric. Mirroring keeps Fabric synchronized with the source database.

## 2. How Does Mirroring Work?

Mirroring has two stages:

### Initial Snapshot

On the first run, Fabric:

1. Connects to Azure SQL Database.
2. Copies the existing data from the selected tables.
3. Stores that data as Delta tables in OneLake.

The initial snapshot is the first complete copy of the existing data.

### Change Replication

After the initial snapshot, Fabric continuously replicates supported changes:

| Operation | Example | Result in Fabric |
| --- | --- | --- |
| INSERT | Add merchant 52 | A new row appears |
| UPDATE | Change a merchant status | The existing row updates |
| DELETE | Delete merchant 10 | The row is removed |

Change replication copies subsequent changes instead of repeatedly copying the entire database.

## 3. Why FinFoundry Chose Mirroring (Decision D2)

The project decision states:

> D2: Replication compute is free.

This means the Fabric capacity is not charged for the mirroring replication operation itself.

Free mirroring replication compute does not mean every Fabric operation is free:

| Operation | Fabric capacity consumption |
| --- | --- |
| Mirroring replication | Free |
| Running Spark notebooks | Consumes capacity |
| Running analytical SQL queries | Consumes capacity |
| Processing data in Silver | Consumes capacity |
| Power BI reporting | May consume capacity |

Mirroring saves ingestion compute, but downstream processing still requires resources.

## 4. Mirroring Stores the Current State

A mirrored table represents the current state of the source table, not a permanent history of every previous value.

For example, if an application moves from `Submitted` to `Approved` and later to `Funded`, the mirrored table shows the latest value: `Funded`. It does not automatically preserve the earlier values as separate historical records.

## 5. How FinFoundry Maintains History

The project uses the `mlp.application_status_history` table to store application status changes as separate records.

| Application table | Application status history table |
| --- | --- |
| Stores the current application status | Stores historical status events |
| Status changes through UPDATE | New events are stored as rows |
| Shows the latest state | Shows the status journey |

For example, the history table can record:

- `Submitted` on Monday
- `Approved` on Tuesday
- `Funded` on Wednesday

Mirroring can replicate the history table too, but the history exists because the source application stores those events; mirroring does not automatically create them.

## 6. Mirroring vs History

A current-state table answers: "What is the status now?"

A history table answers:

- When was the application submitted?
- When was it approved?
- When was it funded?
- How long did approval take?

## 7. Interview / Project Explanation

In the FinFoundry project, Microsoft Fabric Mirroring copies data from Azure SQL Database into Delta tables in OneLake. It initially takes a snapshot of existing data, then automatically replicates inserts, updates, and deletes.

Mirroring was chosen because replication compute is free under design decision D2. Mirroring maintains the current state of source tables. To preserve application status history, FinFoundry uses a separate `application_status_history` table.

## Quick Revision

| Concept | Easy meaning |
| --- | --- |
| Mirroring | Automatically synchronizes source data with Fabric |
| Initial Snapshot | The first copy of existing data |
| Change Replication | Copies subsequent inserts, updates, and deletes |
| Delta Table | Table format used to store mirrored data in OneLake |
| Decision D2 | Mirroring replication compute is free |
| Current State | Latest value of each source row |
| History Table | Stores previous events and status changes |
| `application_status_history` | Tracks the application status journey |

## Submission

Day 06 is submitted for review.
