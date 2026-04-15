import { api } from './client';
import type { Contract } from './types';

export async function fetchContracts(): Promise<Contract[]> {
  const { data } = await api.get<Contract[]>('/contracts');
  return data;
}

export async function fetchContract(id: number): Promise<Contract> {
  const { data } = await api.get<Contract>(`/contracts/${id}`);
  return data;
}
