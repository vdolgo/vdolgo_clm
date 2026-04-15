import { useQuery } from '@tanstack/react-query';
import { Link } from 'react-router-dom';
import { fetchContracts } from '../api/contracts';
import type { ContractStatus } from '../api/types';

const statusLabels: Record<ContractStatus, string> = {
  draft: 'Черновик',
  review: 'На согласовании',
  approved: 'Согласован',
  signed: 'Подписан',
  active: 'Действует',
  expired: 'Истёк',
  terminated: 'Расторгнут',
};

export default function ContractsPage() {
  const { data, isLoading, isError, error } = useQuery({
    queryKey: ['contracts'],
    queryFn: fetchContracts,
  });

  if (isLoading) return <p>Загрузка…</p>;
  if (isError) return <p>Ошибка: {(error as Error).message}</p>;

  const contracts = data ?? [];

  return (
    <section>
      <h1>Договоры</h1>

      {contracts.length === 0 ? (
        <div className="card">
          <p>Договоров пока нет. Создайте первый через API (POST /api/v1/contracts).</p>
        </div>
      ) : (
        <table>
          <thead>
            <tr>
              <th>№</th>
              <th>Название</th>
              <th>Контрагент</th>
              <th>Статус</th>
              <th>Сумма</th>
            </tr>
          </thead>
          <tbody>
            {contracts.map((c) => (
              <tr key={c.id}>
                <td>
                  <Link to={`/contracts/${c.id}`}>{c.number}</Link>
                </td>
                <td>{c.title}</td>
                <td>{c.counterparty?.name ?? '—'}</td>
                <td>
                  <span className={`status ${c.status}`}>{statusLabels[c.status]}</span>
                </td>
                <td>
                  {c.amount ? `${c.amount} ${c.currency}` : '—'}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
