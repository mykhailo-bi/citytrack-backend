from django.db import connection
from complaints.models import ComplaintVote

schema_editor = connection.schema_editor()
schema_editor.__enter__()
schema_editor.create_model(ComplaintVote)
schema_editor.__exit__(None, None, None)
print("Table created successfully")
