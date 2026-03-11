import { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'

const API = 'http://127.0.0.1:8000'

export default function TicketPage() {
  const { bookingId } = useParams()
  const [booking, setBooking] = useState(null)

  useEffect(() => {
    fetch(`${API}/api/ticket/${bookingId}/`)
      .then(r => r.json())
      .then(data => setBooking(data))
  }, [bookingId])

  if (!booking) return <p style={{textAlign:'center', padding:'2rem'}}>Загрузка...</p>

  return (
    <div className="page">
      <header className="page-header">
        <h1 className="page-header__title">Идём<span>в</span>кино</h1>
      </header>
      <main className="page-main">
        <div className="ticket" style={{maxWidth:'400px', margin:'2rem auto', textAlign:'center'}}>
          <h2 className="ticket__title">Ваш билет</h2>
          {booking.qr_code && (
            <img
              src={booking.qr_code.startsWith('http') ? booking.qr_code : `${API}${booking.qr_code}`}
              alt="QR код"
              style={{width:'200px', height:'200px', margin:'1rem auto', display:'block'}}
            />
          )}
          <p><b>Код бронирования:</b> {booking.booking_code}</p>
          <p><b>Имя:</b> {booking.name}</p>
          <p><b>Email:</b> {booking.email}</p>
        </div>
      </main>
    </div>
  )
}