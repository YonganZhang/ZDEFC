FROM python:3.11-slim
WORKDIR /artifact
RUN pip install --no-cache-dir matplotlib numpy pillow
COPY . /artifact
CMD ["bash", "reproduce_tables_and_figs.sh"]
