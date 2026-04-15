from pathlib import Path

from dagster import definitions, load_from_defs_folder


@definitions
def defs():
    return load_from_defs_folder(path_within_project=Path(__file__).parent)


#In Dagster, all defined objects (such as assets) need to be associated with a top-level Definitions object in order to be deployed. 
# When you first created your project with uvx create-dagster project, a definitions.py

# This Definitions object loads the dagster-tutorial module and automatically discovers all assets and other Dagster objects. 
# There is no need to explicitly reference assets as they are created. However, it is good practice to check that the Definitions object can be loaded without error as new Dagster objects are added.

# You can use the dg check defs command to ensure everything in your module loads correctly, and that your project is deployable