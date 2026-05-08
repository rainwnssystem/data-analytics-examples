# AWS Glue + Redshift ETL Pipeline

AWS Glue Visual ETL을 사용해 S3에 저장된 원본 데이터를 읽고, PySpark 스크립트로 변환한 뒤 Amazon Redshift에 적재하는 파이프라인 실습입니다.

<img src="docs/image.png" alt="ETL Pipeline Topology" width="100%"/>

## 사용 기술

- **AWS S3** — 원본(raw) 및 스테이징(staging) 데이터 저장
- **AWS Glue Crawler** — S3 데이터를 스캔해 Data Catalog 테이블 자동 생성
- **AWS Glue Data Catalog** — 테이블 메타데이터 관리
- **AWS Glue Visual ETL, Script editor** — PySpark로 데이터 변환 및 적재
- **Amazon Redshift** — COPY 명령으로 변환 데이터 적재

## 샘플 데이터

| 파일 | 행 수 | 주요 내용 |
|---|:---:|---|
| `data/orders.csv` | 23 | 중복 order_id 3건, null 값 다수, 존재하지 않는 customer_id 2건 |
| `data/customers.csv` | 15 | null customer_name 1건 (C010) |
