# DEZ-Docker-Workshop

# DEZ 2026 Module 1 HW 1

Answers

Question 1: 
pip 25.3 from /usr/local/lib/python3.13/site-packages/pip (python 3.13)

First we run following command to run a container with the name=python:3.13
```
docker run -it --entrypoint=bash python:3.13
```
Then in the terminal of the container run this command:
```
pip  --version
```

Question 2:
  - postgres:5432
  - db:5432

we can connect using the service name or the container name as the hostname from the pgAdmin and use port number 5432 of db which is mapped to a host machine port is 5433. 
