import { api } from './client';
import type { Counterparty } from './types';

export async function fetchCounterparties(): Promise<Counterparty[]> {
  const { data } = await api.get<Counterparty[]>('/counterparties');
  return data;
}
