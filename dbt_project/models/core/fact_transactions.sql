-- Modèle dbt : table de faits transactions (à partir d’un "raw" simulé)
with raw as (
  select
    t.transaction_id,
    t.customer_id,
    t.merchant_id,
    cast(t.amount as decimal(10,2)) as amount,
    t.currency,
    t.status,
    to_timestamp_ntz(t.ts) as ts
  from {{ source('raw','transactions') }} as t
)

select
  transaction_id,
  customer_id,
  merchant_id,
  amount,
  currency,
  status,
  ts,
  date_trunc('day', ts) as day
from raw
