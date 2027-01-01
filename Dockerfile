FROM python:3.12-alpine
WORKDIR /app
COPY score_contract.py ./
USER 65534:65534
ENTRYPOINT ["python", "-I", "-B", "score_contract.py"]
CMD ["--example"]
