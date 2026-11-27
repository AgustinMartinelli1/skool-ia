"use client";

import { useEffect, useState } from "react";
import Nav from "../nav";

export default function Clientes() {
  const [clientes, setClientes] = useState<any[]>([]);
  const [q, setQ] = useState("");

  function cargar(busqueda = "") {
    fetch("/api/clientes?q=" + busqueda)
      .then((r) => r.json())
      .then((d) => setClientes(d.clientes));
  }

  useEffect(() => {
    cargar();
  }, []);

  function borrar(id: number) {
    fetch("/api/clientes?id=" + id, { method: "DELETE" }).then(() => cargar(q));
  }

  return (
    <div className="wrap">
      <Nav />
      <h1>FacturaFácil</h1>
      <h2>Clientes</h2>

      <input
        type="text"
        placeholder="buscar..."
        value={q}
        onChange={(e) => setQ(e.target.value)}
      />
      <button onClick={() => cargar(q)}>buscar</button>

      <table>
        <thead>
          <tr>
            <th>id</th>
            <th>empresa_id</th>
            <th>nombre</th>
            <th>email</th>
            <th>rfc</th>
            <th>telefono</th>
            <th>direccion</th>
            <th>ciudad</th>
            <th>pais</th>
            <th>tarjeta</th>
            <th>notas</th>
            <th>creado</th>
            <th>actualizado</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          {clientes.map((c) => (
            <tr key={c.id}>
              <td>{c.id}</td>
              <td>{c.empresa_id}</td>
              <td>{c.nombre}</td>
              <td>{c.email}</td>
              <td>{c.rfc}</td>
              <td>{c.telefono}</td>
              <td>{c.direccion}</td>
              <td>{c.ciudad}</td>
              <td>{c.pais}</td>
              <td>**** {c.tarjeta_last4}</td>
              <td>{c.notas}</td>
              <td>{c.creado}</td>
              <td>{c.actualizado}</td>
              <td>
                <button className="btn-borrar" onClick={() => borrar(c.id)}>
                  x
                </button>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
