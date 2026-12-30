FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY --chmod=644 app.py skills.py generate_samples.py ./
COPY docs ./docs
ENV PORT=5073 DATA_DIR=/data/peach-bun-art-studio
EXPOSE 5073
CMD ["python3", "app.py"]
