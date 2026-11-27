-- Guard de idempotencia para webhooks de pasarela.
-- Motivo: Pagalo MX reintenta y duplicaba depósitos en la cartera.
create table if not exists eventos_procesados (
  evento_id   text primary key,
  origen      text not null,
  procesado_en timestamptz not null default now()
);

create index if not exists idx_eventos_origen on eventos_procesados (origen);
