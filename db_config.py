import mysql.connector

def get_database_connection():
    connection = mysql.connector.connect(
        host = 'gateway01.ap-southeast-1.prod.aws.tidbcloud.com',
        user = '5s2iRfoNZSNjiiA.root',
        password = 'JPiqQA3somZNl30K',
        database = 'student_task_manager',
        port = 4000
    )
    
    return connection

# def get_database_connection():
#     connection = mysql.connector.connect(
#         host = 'localhost',
#         user = 'root',
#         password = '8485075425',
#         database = 'student_task_manager',
#     )

    # return connection