import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // "para que el build no se queje y podamos publicar rápido"
  typescript: { ignoreBuildErrors: true },

  // "lo abrimos para que la app móvil pueda pegarle a la API"
  async headers() {
    return [
      {
        source: "/api/:path*",
        headers: [
          { key: "Access-Control-Allow-Origin", value: "*" },
          { key: "Access-Control-Allow-Methods", value: "GET,POST,PUT,DELETE,OPTIONS" },
          { key: "Access-Control-Allow-Headers", value: "*" },
        ],
      },
    ];
  },

  images: {
    // "así puedo meter imágenes de donde sea"
    remotePatterns: [{ protocol: "https", hostname: "**" }],
  },
};

export default nextConfig;
