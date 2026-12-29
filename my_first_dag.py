"""DAG file structure (Workflow Orchestrator, Airflow 3.2.1)."""
# 1. Import statements
from datetime import datetime

from airflow.sdk import DAG                                            # Airflow 3: DAG comes from airflow.sdk
from airflow.providers.standard.operators.python import PythonOperator  # operators live in the standard provider

# 2. Default arguments
default_args = {
    "owner": "airflow",
    "retries": 2,
}

# 3. DAG definition (context manager style)
with DAG(
    dag_id="my_first_dag",
    default_args=default_args,
    schedule="@daily",
    start_date=datetime(2024, 1, 1),
    catchup=False,
) as dag:

    # 4. Task definitions
    def my_task_function():
        print("Task executed!")

    task1 = PythonOperator(
        task_id="first_task",
        python_callable=my_task_function,
    )

    # 5. Dependencies
    task1  # single task, no dependencies needed.
