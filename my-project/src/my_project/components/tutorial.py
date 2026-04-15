# NOTE: this component is not being used. We are still using the seperate asset and resource definitions. To use this component, we would need create a YAML file in /defs/
# and remove all the old definitions.

import dagster as dg
from dagster_duckdb import DuckDBResource


class ETL(dg.Model):
    url_path: str
    table: str


class Tutorial(dg.Component, dg.Model, dg.Resolvable):
    duckdb_database: str
    etl_steps: list[ETL]

    def build_defs(self, context: dg.ComponentLoadContext) -> dg.Definitions:
        _etl_assets = []

        for etl in self.etl_steps:

            @dg.asset(name=etl.table)
            def _table(duckdb: DuckDBResource):
                with duckdb.get_connection() as conn:
                    conn.execute(
                        f"""
                        create or replace table {etl.table} as (
                            select * from read_csv_auto('{etl.url_path}')
                        )
                        """
                    )

            _etl_assets.append(_table)

        return dg.Definitions(
            assets=_etl_assets,
            resources={"duckdb": DuckDBResource(database=self.duckdb_database)},
        )

"""
Dagster Component: Tutorial

What is a Component?
--------------------
A Dagster Component is a reusable, configuration-driven way to define Dagster objects
(such as assets, jobs, and resources). Instead of hardcoding assets in Python,
a component allows you to generate them dynamically from configuration (e.g. YAML).

Think of a Component like a factory:
- Input: configuration (from defs.yaml)
- Output: Dagster Definitions (assets, resources, etc.)

What does this component do?
---------------------------
This component defines a simple ETL pipeline that:
1. Reads CSV data from external URLs
2. Loads that data into DuckDB tables

The component:
- Accepts a list of ETL steps (each with a URL and target table)
- Dynamically creates one Dagster asset per ETL step
- Uses a DuckDB resource to execute SQL

Each asset:
- Reads a CSV file from a URL
- Creates or replaces a table in DuckDB with that data

So effectively:
Config (YAML) → Component → Assets → Materialized tables in DuckDB
"""