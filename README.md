# Dagster Overview

## What is Dagster?

Dagster is a data orchestration framework used to build, run, and monitor data pipelines.

It focuses on defining **data assets** and their relationships, then executing them in a reliable, observable way.

---

## Core Concepts

### Assets
An **asset** represents a piece of data (e.g. a table, file, or dataset).

- Defined as Python functions
- Materialized by executing the function
- Can depend on other assets

> Think: “What data do I produce?”

---

### Materialization
**Materializing an asset** means executing its code to produce or update the data.

---

### Jobs
A **job** defines a set of assets (or operations) to run together.

> Think: “What should run?”

---

### Schedules
A **schedule** triggers jobs to run at specific times (e.g. cron).

> Think: “When should it run?”

---

### Resources
**Resources** are external systems or dependencies used by assets.

Examples:
- Databases (e.g. DuckDB)
- APIs
- File systems

> Think: “What does the asset need to run?”

---

### Components
A **component** is a reusable, configuration-driven way to generate Dagster definitions (assets, resources, etc.).

- Takes input from configuration (e.g. YAML)
- Dynamically creates assets

> Think: “A factory that builds assets from config”

---

### Definitions
A **Definitions** object is what Dagster loads. It contains all assets, jobs, resources, and schedules.

---

## About This Repo

This repository is a simple Dagster tutorial project.

It demonstrates how to build a basic end-to-end data pipeline:
- Extract data from external sources (CSV files)
- Load it into a database (DuckDB)
- Define and materialize assets
- Use Dagster concepts like components and resources

This project is for learning purposes only.

## Setup
The repo comes with a provided devcontainer. This dev container has python and UV installed.
The dev container port forwards port 3000.

 1. reopen the workspace in the dev container
 2. run `uv run dg check defs` - checks definitions are correct and any component YAMLs are valid
 3. run `uv run dg dev` - starts the the Dagster dev UI dashboard (on localhost:3000)
