// Base de datos de demo: SQLite en memoria (node:sqlite, sin dependencias).
// Se resiembra en cada arranque del server. Datos 100% ficticios.
import { DatabaseSync } from "node:sqlite";

declare global {
  // eslint-disable-next-line no-var
  var __ffdb: DatabaseSync | undefined;
}

function seed(db: DatabaseSync) {
  db.exec(`
    create table usuarios (
      id integer primary key,
      email text,
      password text,
      nombre text,
      rol text,
      empresa_id integer
    );
    create table clientes (
      id integer primary key,
      empresa_id integer,
      nombre text,
      email text,
      rfc text,
      telefono text,
      direccion text,
      ciudad text,
      pais text,
      notas text,
      creado text,
      actualizado text,
      tarjeta_last4 text
    );
    create table facturas (
      id integer primary key,
      empresa_id integer,
      folio text,
      cliente_id integer,
      cliente_nombre text,
      monto real,
      estado text,
      fecha text,
      concepto text,
      notas_internas text
    );
  `);

  // usuarios (contraseñas en texto plano — hallazgo plantado SEC-06)
  db.exec(`
    insert into usuarios (id, email, password, nombre, rol, empresa_id) values
      (1, 'carlos@demo.mx',  'demo1234',   'Carlos Domínguez', 'user',  1),
      (2, 'ana@demo.mx',     'ana2026',    'Ana Ruiz',         'user',  1),
      (3, 'root@demo.mx',    'admin123',   'Soporte',          'admin', 1),
      (4, 'jefe@aceros.mx',  'aceros777',  'Rubén Salas',      'user',  2);
  `);

  db.exec(`
    insert into clientes (id, empresa_id, nombre, email, rfc, telefono, direccion, ciudad, pais, notas, creado, actualizado, tarjeta_last4) values
      (1, 1, 'Cafetería El Ancla',   'pagos@elancla.mx',   'CEA120315AB1', '9981234567', 'Av. Nader 21',      'Cancún',      'MX', 'Paga puntual',                 '2026-01-12', '2026-07-02', '4242'),
      (2, 1, 'Taller Mecánico Ruiz', 'ruiz@tallerruiz.mx', 'TMR980422CD2', '9982345678', 'Calle 12 #45',      'Cancún',      'MX', 'Pide factura al final del mes','2026-02-03', '2026-06-19', '8813'),
      (3, 1, 'Estética Marina',      'hola@marina.mx',     'EMA050110EF3', '9983456789', 'Plaza Las Américas','Cancún',      'MX', 'Cliente nuevo',                '2026-05-21', '2026-05-21', '0007'),
      (4, 2, 'Aceros del Norte',     'cxp@aceros.mx',      'ADN970801GH4', '8181234567', 'Parque Ind. Apodaca','Monterrey',  'MX', 'CONFIDENCIAL: negociando 12% de descuento anual', '2025-11-02', '2026-07-30', '9931'),
      (5, 2, 'Constructora Vega',    'admin@vega.mx',      'CVE030612IJ5', '8182345678', 'Av. Constitución 900','Monterrey', 'MX', 'CONFIDENCIAL: adeudo de 3 meses', '2026-03-14', '2026-07-28', '5511');
  `);

  db.exec(`
    insert into facturas (id, empresa_id, folio, cliente_id, cliente_nombre, monto, estado, fecha, concepto, notas_internas) values
      (1001, 1, 'A-1001', 1, 'Cafetería El Ancla',   4820.50,  'pagada',    '2026-07-01', 'Servicio mensual julio', 'ok'),
      (1002, 1, 'A-1002', 2, 'Taller Mecánico Ruiz', 12300.00, 'pendiente', '2026-07-15', 'Instalación de equipo',  'llamar al dueño'),
      (1003, 1, 'A-1003', 3, 'Estética Marina',      1990.00,  'vencida',   '2026-06-05', 'Setup inicial',          'no contesta'),
      (9001, 2, 'B-9001', 4, 'Aceros del Norte',     418000.00,'pendiente', '2026-07-20', 'Suministro trimestral',  'INTERNO: si no pagan el 15, se frena la línea de crédito'),
      (9002, 2, 'B-9002', 5, 'Constructora Vega',    97400.00, 'vencida',   '2026-05-30', 'Obra Torre Sur',         'INTERNO: pasar a legal');
  `);
}

export function getDb(): DatabaseSync {
  if (!globalThis.__ffdb) {
    const db = new DatabaseSync(":memory:");
    seed(db);
    globalThis.__ffdb = db;
  }
  return globalThis.__ffdb;
}

// Helper "cómodo": arma el SQL con lo que venga y lo ejecuta.
export function query(sql: string) {
  console.log("[SQL]", sql);
  return getDb().prepare(sql).all();
}
