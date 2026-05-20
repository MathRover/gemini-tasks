import os.path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/tasks']


def get_tasks_service():
    creds = None
    # O token.json guarda seu login; ele é criado na primeira vez
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return build('tasks', 'v1', credentials=creds)


def create_task(title, notes=None, due=None):
    service = get_tasks_service()

    # Monta o corpo da tarefa
    task_body = {
        'title': title,
        'notes': notes
    }
    if due:
        task_body['due'] = due  # Formato: 2026-05-20T12:00:00Z

    # Insere na lista padrão ('@default')
    result = service.tasks().insert(tasklist='@default', body=task_body).execute()
    return result