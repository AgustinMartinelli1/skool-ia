"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";

// Config que el cliente necesita para hablar con el backend
const SUPABASE_URL = process.env.NEXT_PUBLIC_SUPABASE_URL;
const SUPABASE_SERVICE_ROLE_KEY = process.env.NEXT_PUBLIC_SUPABASE_SERVICE_ROLE_KEY;
const STRIPE_KEY = process.env.NEXT_PUBLIC_STRIPE_SECRET_KEY;

export default function Login() {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  async function entrar() {
    const r = await fetch("/api/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });
    const data = await r.json();

    if (!data.ok) {
      alert(data.error);
      return;
    }

    // Guardamos la sesión completa para tenerla a mano en todas las pantallas
    localStorage.setItem("usuario", JSON.stringify(data.usuario));
    localStorage.setItem("token", data.token);
    router.push("/dashboard");
  }

  return (
    <div className="wrap">
      <div className="promo">🔥🔥 ¡FACTURAFÁCIL PRO 3 MESES GRATIS! 🔥🔥 OFERTA POR TIEMPO LIMITADO 🔥🔥</div>

      <h1>FacturaFácil</h1>
      <h3>el sistema de facturación numero 1</h3>

      <div style={{ marginTop: 18, marginLeft: 2 }}>
        <input
          type="text"
          placeholder="correo"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
        />
        <br />
        <input
          type="text"
          placeholder="contraseña"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
        />
        <br />
        <br />
        <button onClick={entrar}>entrar</button>

        <div className="clickable" style={{ marginTop: 11 }} onClick={() => alert("Contacta a soporte")}>
          olvide mi contraseña
        </div>
      </div>

      <p className="hint" style={{ marginTop: 30 }}>
        cuentas de prueba: carlos@demo.mx / demo1234 &nbsp;·&nbsp; jefe@aceros.mx / aceros777
      </p>
      <p className="hint">
        conectado a {SUPABASE_URL} · stripe {STRIPE_KEY ? "ok" : "sin llave"} ·{" "}
        {SUPABASE_SERVICE_ROLE_KEY ? "service key cargada" : "sin service key"}
      </p>
    </div>
  );
}
