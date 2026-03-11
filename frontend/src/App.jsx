import { Routes, Route } from 'react-router-dom'
import IndexPage from './pages/IndexPage'
import HallPage from './pages/HallPage'
import PaymentPage from './pages/PaymentPage'
import TicketPage from './pages/TicketPage'

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<IndexPage />} />
      <Route path="/session/:sessionId/hall" element={<HallPage />} />
      <Route path="/session/:sessionId/booking" element={<PaymentPage />} />
      <Route path="/ticket/:bookingId" element={<TicketPage />} />
    </Routes>
  )
}