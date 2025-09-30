-- Table d’alertes fraude : joint la table des scores (chargée par pipeline ML)
-- Ici on suppose une table externe/seed "fraud_scores" disponible dans le schéma raw
with tx as (
  select * from {{ ref('fact_transactions') }}
),
scores as (
  select
    transaction_id,
    cast(fraud_score as double) as fraud_score,
    try_to_timestamp_ntz(scored_at) as scored_at,
    model_version
  from {{ source('raw','fraud_scores') }}
)

select
  tx.transaction_id,
  tx.customer_id,
  tx.merchant_id,
  scores.fraud_score,
  scores.model_version,
  coalesce(scores.scored_at, tx.ts) as alert_date,
  case
    when scores.fraud_score >= 0.90 then 'BLOCK'
    when scores.fraud_score >= 0.60 then '2FA'
    else 'ALLOW'
  end as decision
from tx
left join scores using (transaction_id)
