"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import Nav from "../nav";

export default function Dashboard() {
  const router = useRouter();
  const [facturas, setFacturas] = useState<any[]>([]);
  const [usuario, setUsuario] = useState<any>(null);

  useEffect(() => {
    // Protección de la ruta
    const u = localStorage.getItem("usuario");
    if (!u) {
      router.push("/");
      return;
    }
    const parsed = JSON.parse(u);
    setUsuario(parsed);

    fetch("/api/facturas?empresa_id=" + parsed.empresa_id)
      .then((r) => r.json())
      .then((d) => setFacturas(d.facturas));
  }, []);

  const total = facturas.reduce((a, f) => a + f.monto, 0);
  const pendientes = facturas.filter((f) => f.estado === "pendiente");
  const vencidas = facturas.filter((f) => f.estado === "vencida");

  return (
    <div className="wrap">
      <Nav />
      <div className="promo">🔥🔥 ¡FACTURAFÁCIL PRO 3 MESES GRATIS! 🔥🔥</div>

      <h1>FacturaFácil</h1>
      <h2>Dashboard</h2>
      <p>bienvenido {usuario?.nombre}</p>

      <div className="cards">
        <div className="card">
          <div className="n">{facturas.length}</div>
          <div className="l">facturas</div>
        </div>
        <div className="card">
          <div className="n">${total.toFixed(2)}</div>
          <div className="l">total facturado mxn</div>
        </div>
        <div className="card">
          <div className="n">{pendientes.length}</div>
          <div className="l">pendientes</div>
        </div>
        <div className="card">
          <div className="n">{vencidas.length}</div>
          <div className="l">vencidas</div>
        </div>
      </div>

      <h2>Últimas facturas</h2>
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
            </tr>
          ))}
        </tbody>
      </table>

      <p className="hint" style={{ marginTop: 24 }}>
        FacturaFácil v0.1 · si algo no carga recarga la pagina
      </p>
    </div>
  );
}
