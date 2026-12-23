# Azure DP-900 Labs

Hands-on Azure data labs by **Stephen Adu-Boahen**: a physician-trained (MBBS) business analyst building skills in Azure, SQL and healthcare data.

I'm working through the Microsoft Azure Data Fundamentals (DP-900) topics with real cloud resources, not just reading. Each lab has the code, screenshots and notes on what I learned.

## Labs

| Lab | Topic | Status |
|-----|-------|--------|
| 01: Azure SQL Database | Relational data, SQL queries, CRUD | Complete |
| 02: Azure Storage | Blob, Table and File storage | Complete |
| 03: Azure Cosmos DB | Non-relational (JSON) data | Complete |
| 04: Power BI | Reporting on Azure SQL data | Complete |
| 05: Healthcare analytics project | Synthetic patient data, SQL and Power BI | Planned |

## Lab 01: Azure SQL Database

**Environment:** Azure SQL Database (free offer, serverless), AdventureWorksLT sample data, Azure portal Query editor.

**Setup:** deployed with overage billing disabled, a $5 monthly budget alert, and a firewall rule limited to my client IP.

| # | Skill | Query | Result |
|---|-------|-------|--------|
| 1 | SELECT, TOP, ORDER BY | [sql](01_top_products.sql) | [png](01_top_products.png) |
| 2 | WHERE with AND | [sql](02_where.sql) | [png](02_where.png) |
| 3 | GROUP BY, COUNT, AVG | [sql](03_groupby.sql) | [png](03_groupby.png) |
| 4 | JOIN across tables | [sql](04_join.sql) | [png](04_join.png) |
| 5 | CREATE TABLE | [sql](05_create_table.sql) | [png](05_create_table.png) |
| 6 | INSERT | [sql](06_insert.sql) | [png](06_insert.png) |
| 7 | UPDATE | [sql](07_update.sql) | [png](07_update.png) |
| 8 | DELETE | [sql](08_delete.sql) | [png](08_delete.png) |

### Example: top products by price

```sql
SELECT TOP 10 ProductID, Name, Color, ListPrice
FROM SalesLT.Product
ORDER BY ListPrice DESC;
```

![Top products query](01_top_products.png)

### Key takeaways

- Primary and foreign keys link tables, which is what makes a database relational.
- `NULL` means unknown, so use `IS NULL` or `IS NOT NULL`, never `= NULL`.
- Always use `WHERE` with `UPDATE` and `DELETE`, or you change every row.
- Cloud cost control: free tier, budget alerts, and deleting resources after labs.

> The `Patients` table uses **fake data only**. No real patient information is used in this repo.

## Lab 02: Azure Storage

**Environment:** one general-purpose v2 storage account (Standard performance, locally-redundant storage) in Central US.

| Storage type | What I did | Screenshot |
|--------------|-----------|------------|
| Blob (unstructured files) | Created a private container and uploaded a file | [png](09_blob_container.png) |
| Table (NoSQL key-value) | Created a table and added entities, one with an extra property | [png](10_table_storage.png) |
| Files (network share) | Created an SMB file share and uploaded a file | [png](11_file_share.png) |

### Key takeaways

- Blob storage holds unstructured data (files, images, video) in a storage account → container → blob hierarchy.
- Table storage is schemaless: different rows can have different properties, unlike a SQL table with fixed columns.
- Azure Files provides a managed network file share.
- LRS keeps three copies of the data in one region, the cheapest redundancy option.

## Lab 03: Azure Cosmos DB

**Environment:** Azure Cosmos DB for NoSQL account (free tier, provisioned throughput at 400 RU/s), database `healthdb`, container `patients` with partition key `/clinicId`.

| Step | What I did | Screenshot |
|------|-----------|------------|
| Documents | Added two JSON patient documents (fake data); one has a nested medications list | [png](12_cosmos_items.png) |
| Query | Filtered documents with a SQL-style query | [png](13_cosmos_query.png) |

### Key takeaways

- Cosmos DB stores JSON documents in containers, with no fixed schema.
- Documents can nest arrays and objects, which fits healthcare data standards like FHIR.
- The partition key controls how data is distributed, and the free tier gives 1,000 RU/s and 25 GB.
- Querying uses a SQL-like syntax (`SELECT ... FROM c WHERE ...`).

## Lab 04: Power BI

**Environment:** Power BI Desktop on Windows, connected to the `labdb` database from Lab 01 in Import mode. Five tables loaded: `Customer`, `Product`, `ProductCategory`, `SalesOrderHeader` and `SalesOrderDetail` (the `SalesLT` schema).

**Data model:** each link runs from the "one" side to the "many" side.
- `ProductCategory` (1) → `Product` (*)
- `Product` (1) → `SalesOrderDetail` (*)
- `SalesOrderHeader` (1) → `SalesOrderDetail` (*)
- `Customer` (1) → `SalesOrderHeader` (*)

**Measure:** one DAX measure, reused by every visual so they all calculate the same number.

```dax
Total Revenue = SUM('SalesLT SalesOrderDetail'[LineTotal])
```

| Visual | What it shows |
|--------|---------------|
| Card | Total revenue ($709K) |
| Bar chart | Revenue by product category, sorted highest to lowest |
| Table | Top 10 products by revenue, using a Top N filter (total $272,221) |

![Power BI report](04_powerbi_report.png)

The report file is [04_powerbi_report.pbix](04_powerbi_report.pbix). `Customer` is loaded but not used in these visuals, so it's ready for the healthcare project in Lab 05.

### Key takeaways

- Power BI detected the relationships automatically from the key columns, but I checked the direction of each one: the "one" side is the lookup table, and the "many" side holds the transactions.
- Defining `Total Revenue` once as a measure, rather than dragging `LineTotal` into each visual, keeps every number consistent.
- A Top N filter limits a table to its highest values. Sort by the measure, not alphabetically, so the ranking reads correctly.

## Lab 05: Healthcare analytics project (planned)

Synthetic patient data, modelled in SQL and reported in Power BI. Details to follow.

## Goal

Healthcare data and analytics roles on Azure. Next steps: Lab 05 (healthcare analytics project), PL-300 (Power BI), then healthcare data standards (FHIR/HL7).

## Connect

[LinkedIn](https://www.linkedin.com/in/stephen-adu-boahen-360a3326a)
