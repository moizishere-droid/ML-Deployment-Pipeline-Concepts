FROM python:3.7
WORKDIR /app
COPY . /app
RUN pip install --default-timeout=100 -r requirements.txt
EXPOSE 8501
CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0", "--server.port=8501"]
