import { useQuery } from '@tanstack/react-query';
import { Link, useParams } from 'react-router-dom';
import { fetchContract } from '../api/contracts';

export default function ContractDetailPage() {
  const { id } = useParams<{ id: string }>();
  const contractId = Number(id);

  const { data, isLoading, isError, error } = useQuery({
    queryKey: ['contract', contractId],
    queryFn: () => fetchContract(contractId),
    enabled: Number.isFinite(contractId),
  });

  if (isLoading) return <p>Загрузка…</p>;
  if (isError) return <p>Ошибка: {(error as Error).message}</p>;
  if (!data) return null;

  return (
    <section>
      <p><Link to="/contracts">← К списку</Link></p>
      <h1>{data.title}</h1>
      <div className="card">
        <p><b>Номер:</b> {data.number}</p>
        <p><b>Статус:</b> <span className={`status ${data.status}`}>{data.status}</span></p>
        <p><b>Контрагент:</b> {data.counterparty?.name ?? '—'}</p>
        <p><b>Период:</b> {data.date_start ?? '—'} — {data.date_end ?? '—'}</p>
        <p><b>Сумма:</b> {data.amount ? `${data.amount} ${data.currency}` : '—'}</p>
        {data.subject && <p><b>Предмет:</b> {data.subject}</p>}
      </div>
    </section>
  );
}
