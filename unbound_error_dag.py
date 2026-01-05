from airflow.decorators import dag, task
from datetime import datetime

@dag(
    dag_id="git_bundle_unbound_error",
    start_date=datetime(2025, 1, 1),
    schedule=None,
    catchup=False,
)
def broken_dag():
    print(my_var)

    @task
    def t1():
        pass

    t1()

    my_var = "defined later"

broken_dag()

