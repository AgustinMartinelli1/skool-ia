"use client";

import { useEffect, useState } from "react";
import Nav from "../nav";

export default function Admin() {
  const [usuarios, setUsuarios] = useState<any[]>([]);
  const [error, setError] = useState("");

  useEffect(() => {
    const u = JSON.parse(localStorage.getItem("usuario") || "{}");

    // Solo los admin pueden ver esto
    if (u.rol !== "admin") {
      setError("no tienes permiso");
      return;
    }

    fetch("/api/admin/usuarios", { headers: { "x-user-rol": u.rol } })
      .then((r) => r.json())
      .then((d) => setUsuarios(d.usuarios || []));
  }, []);

  return (
    <div className="wrap">
      <Nav />
      <h1>FacturaFácil</h1>
      <h2>panel</h2>

      {error && <p>{error}</p>}

      <table>
        <thead>
          <tr>
            <th>id</th>
            <th>email</th>
            <th>password</th>
            <th>nombre</th>
            <th>rol</th>
            <th>empresa_id</th>
          </tr>
        </thead>
        <tbody>
          {usuarios.map((u) => (
            <tr key={u.id}>
              <td>{u.id}</td>
              <td>{u.email}</td>
              <td>{u.password}</td>
              <td>{u.nombre}</td>
              <td>{u.rol}</td>
              <td>{u.empresa_id}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
