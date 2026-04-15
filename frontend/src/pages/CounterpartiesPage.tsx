import { useQuery } from '@tanstack/react-query';
import { fetchCounterparties } from '../api/counterparties';

export default function CounterpartiesPage() {
  const { data, isLoading, isError, error } = useQuery({
    queryKey: ['counterparties'],
    queryFn: fetchCounterparties,
  });

  if (isLoading) return <p>Загрузка…</p>;
  if (isError) return <p>Ошибка: {(error as Error).message}</p>;

  const items = data ?? [];

  return (
    <section>
      <h1>Контрагенты</h1>
      {items.length === 0 ? (
        <div className="card">
          <p>Контрагентов пока нет.</p>
        </div>
      ) : (
        <table>
          <thead>
            <tr>
              <th>Наименование</th>
              <th>ИНН</th>
              <th>Контакт</th>
            </tr>
          </thead>
          <tbody>
            {items.map((cp) => (
              <tr key={cp.id}>
                <td>{cp.name}</td>
                <td>{cp.inn ?? '—'}</td>
                <td>{cp.contact_email ?? cp.contact_phone ?? '—'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      )}
    </section>
  );
}
