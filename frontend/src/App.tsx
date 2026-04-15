import { Link, Navigate, Route, Routes } from 'react-router-dom';
import ContractsPage from './pages/ContractsPage';
import ContractDetailPage from './pages/ContractDetailPage';
import CounterpartiesPage from './pages/CounterpartiesPage';

export default function App() {
  return (
    <div className="app">
      <header className="topbar">
        <Link to="/" className="logo">CLM</Link>
        <nav>
          <Link to="/contracts">Договоры</Link>
          <Link to="/counterparties">Контрагенты</Link>
        </nav>
      </header>

      <main className="content">
        <Routes>
          <Route path="/" element={<Navigate to="/contracts" replace />} />
          <Route path="/contracts" element={<ContractsPage />} />
          <Route path="/contracts/:id" element={<ContractDetailPage />} />
          <Route path="/counterparties" element={<CounterpartiesPage />} />
          <Route path="*" element={<p>Страница не найдена</p>} />
        </Routes>
      </main>
    </div>
  );
}
