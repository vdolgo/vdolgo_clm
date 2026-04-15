export type ContractStatus =
  | 'draft'
  | 'review'
  | 'approved'
  | 'signed'
  | 'active'
  | 'expired'
  | 'terminated';

export interface CounterpartyBrief {
  id: number;
  name: string;
  inn?: string | null;
}

export interface Contract {
  id: number;
  number: string;
  title: string;
  subject?: string | null;
  counterparty_id: number;
  responsible_user_id?: number | null;
  status: ContractStatus;
  date_start?: string | null;
  date_end?: string | null;
  amount?: string | null;
  currency: string;
  created_at: string;
  updated_at: string;
  counterparty?: CounterpartyBrief | null;
}

export interface Counterparty {
  id: number;
  name: string;
  inn?: string | null;
  kpp?: string | null;
  address?: string | null;
  contact_email?: string | null;
  contact_phone?: string | null;
  created_at: string;
  updated_at: string;
}
