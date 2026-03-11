import { useState, useEffect } from 'react'
import { useParams, useLocation, useNavigate } from 'react-router-dom'

const API = 'http://127.0.0.1:8000'

export default function PaymentPage() {
  const { sessionId } = useParams()
  const location = useLocation()
  const navigate = useNavigate()
  const seatIds = location.state?.seatIds || []
  const [session, setSession] = useState(null)
  const [seats, setSeats] = useState([])
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [error, setError] = useState('')

  useEffect(() => {
    fetch(`${API}/api/hall/${sessionId}/`)
      .then(r => r.json())
      .then(data => {
        setSession(data.session)
        setSeats(data.seats.filter(s => seatIds.includes(s.id)))
      })
  }, [sessionId])

  const totalPrice = seats.reduce((sum, seat) => {
    return sum + (seat.seat_type === 'vip' ? parseFloat(session?.price_vip || 0) : parseFloat(session?.price_standard || 0))
  }, 0)

  const handleSubmit = () => {
    if (!name || !email) {
      setError('Заполните все поля')
      return
    }
    fetch(`${API}/api/booking/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ session_id: sessionId, seat_ids: seatIds, name, email })
    })
      .then(r => r.json())
      .then(data => {
        if (data.error) {
          setError(data.error)
        } else {
          navigate(`/ticket/${data.id}`)
        }
      })
  }

  if (!session) return <p style={{textAlign:'center', padding:'2rem'}}>Загрузка...</p>

  return (
    <div className="page">
      <header className="page-header">
        <h1 className="page-header__title">Идём<span>в</span>кино</h1>
      </header>
      <main className="page-main">
        <div className="ticket">
          <h2 className="ticket__title">Бронирование</h2>
          <p><b>Фильм:</b> {session.film.title}</p>
          <p><b>Зал:</b> {session.hall.name}</p>
          <p><b>Сеанс:</b> {session.date} {session.time_start.slice(0,5)}</p>
          <p><b>Места:</b> {seats.map(s => `Ряд ${s.row}, место ${s.seat_number}`).join('; ')}</p>
          <p><b>Итого:</b> {totalPrice} руб.</p>
          {error && <p style={{color:'red'}}>{error}</p>}
          <input placeholder="Ваше имя" value={name} onChange={e => setName(e.target.value)}
            style={{display:'block', margin:'1rem 0', padding:'0.5rem', width:'100%'}} />
          <input placeholder="Email" value={email} onChange={e => setEmail(e.target.value)}
            style={{display:'block', margin:'1rem 0', padding:'0.5rem', width:'100%'}} />
          <button onClick={handleSubmit}
            style={{background:'#C40000', color:'white', padding:'0.75rem 2rem', border:'none', cursor:'pointer'}}>
            Получить билет
          </button>
        </div>
      </main>
    </div>
  )
}