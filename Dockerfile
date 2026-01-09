FROM ubuntu:20.04 
RUN apt-get update && apt-get install -y python3 python3-pip 
RUN pip3 install flask
WORKDIR /app 
COPY ./main.py ./main.py   
CMD ["python3", "main.py"] 

