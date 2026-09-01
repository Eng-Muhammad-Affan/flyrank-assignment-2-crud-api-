## FlyRank AI | CRUD API 

### Getting started:
double click the file `run.cmd` to get started . This will 
- Clone repository 
- Install dependencies 
- Start the server and kill process when you exits the window

on linux , you can run `run.sh`

## Prequisites:

- python 3.14 
- uv latest 
- git 

## CURL output: 
```plain text
E:\flyrank-assignment-1-crud-api>curl -i http://localhost:8000
HTTP/1.1 200 OK
date: Wed, 26 Aug 2026 13:03:20 GMT
server: uvicorn
content-length: 58
content-type: application/json

{"name":"Task API","version":"1.0","endpoints":["/tasks"]}
E:\flyrank-assignment-1-crud-api>
```

## Endpoints:
| endpoint            | method   | description               |
|---------------------|----------|---------------------------|
| /                   | GET      | server info               |
| /health             | GET      | server status and health  |
| /tasks              | GET      | get list of all tasks     |
| /tasks              | POST     | add new task              |
| /tasks/{task_id}    | GET      | task details              |
| /tasks/{task_id}    | PATCH    | update task               |
| /tasks/{task_id}    | DELETE   | delete task               |