# AWS Glue + S3 ETL Pipeline

AWS Glue Visual ETL을 사용해 S3에 저장된 CSV와 Parquet 원본 데이터를 JOIN하고, null·중복을 제거한 뒤 변환된 데이터를 다시 S3에 저장하는 파이프라인 실습입니다.

<img src="docs/image.png">

## 사용 기술

- **AWS S3** — 원본(raw) 및 변환(transformed) 데이터 저장
- **AWS Glue Crawler** — S3 데이터를 스캔해 Data Catalog 테이블 자동 생성
- **AWS Glue Data Catalog** — 테이블 메타데이터 관리
- **AWS Glue Visual ETL, Script editor** — 드래그앤드롭으로 ETL 파이프라인 구성


## 샘플 데이터

| 파일 | 형식 | 주요 내용 |
|---|---|---|
| `data/customers.csv` | CSV | 고객 정보 15행 (null·중복 포함) |
| `data/orders.parquet` | Parquet | 주문 정보 20행 (null·join 불일치 포함) |

`orders.parquet` 생성:

```bash
cd data/
python generate_orders_parquet.py
```
