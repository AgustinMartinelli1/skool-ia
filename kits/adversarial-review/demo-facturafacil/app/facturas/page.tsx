"use client";

import { useEffect, useState } from "react";
import Nav from "../nav";

export default function Facturas() {
  const [facturas, setFacturas] = useState<any[]>([]);
  const [detalle, setDetalle] = useState<any>(null);
  const [nueva, setNueva] = useState({ cliente_nombre: "", monto: "", concepto: "", notas_internas: "" });

  function cargar() {
    const u = JSON.parse(localStorage.getItem("usuario") || "{}");
    fetch("/api/facturas?empresa_id=" + u.empresa_id)
      .then((r) => r.json())
      .then((d) => setFacturas(d.facturas));
  }

  useEffect(() => {
    cargar();
  }, []);

  function verDetalle(id: number) {
    fetch("/api/facturas/" + id)
      .then((r) => r.json())
      .then((d) => setDetalle(d.factura));
  }

  function crear() {
    const u = JSON.parse(localStorage.getItem("usuario") || "{}");
    fetch("/api/facturas", {
      method: "POST",
      body: JSON.stringify({
        ...nueva,
        empresa_id: u.empresa_id,
        cliente_id: 1,
        folio: "A-" + Math.floor(Math.random() * 9999),
        estado: "pendiente",
        fecha: "2026-08-12",
      }),
    }).then(() => {
      alert("listo");
      cargar();
    });
  }

  return (
    <div className="wrap">
      <Nav />
      <h1>FacturaFácil</h1>
      <h2>Mis Facturas</h2>

      <h3>nueva factura</h3>
      <input
        placeholder="cliente"
        value={nueva.cliente_nombre}
        onChange={(e) => setNueva({ ...nueva, cliente_nombre: e.target.value })}
      />
      <input
        placeholder="monto"
        value={nueva.monto}
        onChange={(e) => setNueva({ ...nueva, monto: e.target.value })}
      />
      <input
        placeholder="concepto"
        value={nueva.concepto}
        onChange={(e) => setNueva({ ...nueva, concepto: e.target.value })}
      />
      <br />
      <textarea
        placeholder="notas internas"
        value={nueva.notas_internas}
        onChange={(e) => setNueva({ ...nueva, notas_internas: e.target.value })}
      />
      <br />
      <button className="btn-ok" onClick={crear}>
        guardar
      </button>

      <h2>Listado</h2>
      <table>
        <thead>
          <tr>
            <th>id</th>
            <th>folio</th>
            <th>cliente</th>
            <th>monto</th>
            <th>estado</th>
            <th>fecha</th>
            <th>concepto</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {facturas.map((f) => (
            <tr key={f.id}>
              <td>{f.id}</td>
              <td>{f.folio}</td>
              <td>{f.cliente_nombre}</td>
              <td>{f.monto}</td>
              <td className={"tag-" + f.estado}>{f.estado}</td>
              <td>{f.fecha}</td>
              <td>{f.concepto}</td>
              <td>
                <span className="clickable" onClick={() => verDetalle(f.id)}>
                  ver
                </span>
              </td>
            </tr>
          ))}
        </tbody>
      </table>

      {detalle && (
        <div className="modal">
          <h3>Factura {detalle.folio}</h3>
          <p>
            {detalle.cliente_nombre} · ${detalle.monto} · {detalle.estado}
          </p>
          <p>{detalle.concepto}</p>
          <h3>notas internas</h3>
          {/* las notas aceptan formato html para poder resaltar cosas */}
          <div dangerouslySetInnerHTML={{ __html: detalle.notas_internas || "" }} />
          <br />
          <button onClick={() => setDetalle(null)}>cerrar</button>
        </div>
      )}
    </div>
  );
}
