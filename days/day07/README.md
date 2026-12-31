# Day 07: Microsoft Fabric File Load and NotebookUtils

## 1. What is File Load?

File Load means taking data from a file, such as a CSV, and loading it into a Microsoft Fabric Lakehouse.

For the FinFoundry project:

1. Receive a CSV file containing customer data.
2. Upload it to `LH_Bronze`.
3. Fabric reads the file.
4. Fabric adds four extra columns to track where the data came from and when it was loaded.
5. The data is saved in a Bronze Delta table.

### Example

Original `customers.csv` data:

| CustomerID | Name | City |
| --- | --- | --- |
| 101 | Rahul | Pune |
| 102 | Amit | Mumbai |
| 103 | Priya | Delhi |

After loading into Bronze:

| CustomerID | Name | _batch_id | _load_ts | _source | _file_name |
| --- | --- | --- | --- | --- | --- |
| 101 | Rahul | B001 | 2026-12-31 10:00 | CSV | customers.csv |
| 102 | Amit | B001 | 2026-12-31 10:00 | CSV | customers.csv |
| 103 | Priya | B001 | 2026-12-31 10:00 | CSV | customers.csv |

### Understanding the Four Bronze Columns

| Column | Meaning | Purpose |
| --- | --- | --- |
| `_batch_id` | Unique ID for a loading operation | Identifies which load inserted the records |
| `_load_ts` | Loading timestamp | Records when the data was loaded |
| `_source` | Source system | Identifies where the data originated |
| `_file_name` | Original file name | Identifies which file supplied the records |

These columns support data lineage and data traceability. They help answer:

- Which batch loaded the records?
- When were they loaded?
- Where did they come from?
- Which file supplied them?

## 2. What is NotebookUtils in Microsoft Fabric?

NotebookUtils is a utility library for performing operations inside Microsoft Fabric notebooks. It can view files, create folders, copy or move files, delete files, and check whether files exist.

File system operations use `notebookutils.fs`.

### Important Commands

| Command | Purpose |
| --- | --- |
| `notebookutils.fs.ls()` | List files and folders |
| `notebookutils.fs.mkdirs()` | Create a folder |
| `notebookutils.fs.cp()` | Copy a file |
| `notebookutils.fs.mv()` | Move a file |
| `notebookutils.fs.rm()` | Delete a file or folder |
| `notebookutils.fs.exists()` | Check whether a file exists |
| `notebookutils.fs.head()` | Read the beginning of a file |

### Examples

List files:

```python
notebookutils.fs.ls("Files/")
```

Create a folder:

```python
notebookutils.fs.mkdirs("Files/Customers")
```

Copy a file:

```python
notebookutils.fs.cp(
    "Files/customers.csv",
    "Files/Customers/customers.csv"
)
```

Move a file:

```python
notebookutils.fs.mv(
    "Files/customers.csv",
    "Files/Customers/customers.csv"
)
```

Delete a file:

```python
notebookutils.fs.rm("Files/customers.csv")
```

## 3. Practical Example: Load CSV into the Bronze Lakehouse

In the `FFDW-Data-Dev` workspace:

1. Open `LH_Bronze`.
2. Upload `customers.csv` into `Files`.
3. Create a Fabric notebook.
4. Attach `LH_Bronze` as the default Lakehouse.
5. Run:

```python
from pyspark.sql.functions import lit, current_timestamp
import uuid

# Read CSV file
df = spark.read.option("header", True).csv(
    "Files/customers.csv"
)

# Generate unique batch ID
batch_id = str(uuid.uuid4())

# Add Bronze tracking columns
df_bronze = (
    df.withColumn("_batch_id", lit(batch_id))
      .withColumn("_load_ts", current_timestamp())
      .withColumn("_source", lit("CSV"))
      .withColumn("_file_name", lit("customers.csv"))
)

# Save as Bronze Delta table
df_bronze.write.format("delta") \
    .mode("append") \
    .saveAsTable("bronze_customers")

display(df_bronze)
```

The CSV records are stored in a Bronze Delta table with four additional tracking columns.

For a production file-load process, also handle duplicate loads, schema validation, and failed files.

## 4. File Load vs NotebookUtils

| File Load | NotebookUtils |
| --- | --- |
| Loads file data into Fabric tables | Manages files and folders |
| Uses Spark, pipelines, or other ingestion tools | Uses utility commands |
| Can add tracking columns | Can copy, move, list, or delete files |
| Example: CSV to Bronze Delta table | Example: Move a CSV to an archive folder |

### FinFoundry Reminder

- **File Load:** Bringing data into Bronze.
- **Bronze tracking columns:** Remembering where, when, and how data arrived.
- **`NotebookUtils.fs`:** Managing files inside Fabric.

## Submission

Day 07 is submitted for review.
