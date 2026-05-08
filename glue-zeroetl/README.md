# AWS Glue Zero-ETL Pipeline

DynamoDB 테이블 데이터를 코드 없이 S3로 내보내고, AWS Glue Data Catalog + Amazon Athena로 조회하는 Zero-ETL 파이프라인 실습입니다.

<img src="./docs/image.png" alt="Zero-ETL Pipeline Topology" width="100%"/>

## 사용 기술

- **Amazon DynamoDB** — 원본 데이터 저장 및 Export to S3 / Streams 제공
- **AWS S3** — 내보낸 데이터 저장 (General Purpose 버킷)
- **AWS Glue Crawler** — S3 데이터를 스캔해 Data Catalog 테이블 자동 생성
- **AWS Glue Data Catalog** — 테이블 메타데이터 관리
- **Amazon Athena** — Data Catalog 기반 SQL 조회

## 샘플 데이터

| 파일 | 행 수 | 주요 내용 |
|---|:---:|---|
| `data/users.json` | 10 | 테스트용 사용자 (user_id, name, email) |
| `data/batchwriteitem.py` | — | DynamoDB `users` 테이블에 샘플 데이터 적재 스크립트 |
