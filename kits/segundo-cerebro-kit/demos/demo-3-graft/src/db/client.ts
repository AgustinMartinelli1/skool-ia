/** Cliente de Postgres. Postgres es SIEMPRE la fuente de verdad. */
export interface Db {
  query(sql: string, params?: unknown[]): Promise<Record<string, unknown>[]>;
}

export const db: Db = {
  async query(sql, params = []) {
    void sql; void params;
    throw new Error("conectar el pool real en producción");
  },
};
