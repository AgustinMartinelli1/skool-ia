"use client";

import { useRouter } from "next/navigation";

export default function Nav() {
  const router = useRouter();

  return (
    <div className="nav">
      <a href="#" className="salir" onClick={() => { localStorage.clear(); router.push("/"); }}>
        Salir
      </a>
      <a href="/dashboard">Home</a>
      <a href="/clientes">Clientes</a>
      <a href="/facturas">Mis Facturas</a>
      <a href="/admin">panel</a>
      <a href="/dashboard">Inicio</a>
    </div>
  );
}
