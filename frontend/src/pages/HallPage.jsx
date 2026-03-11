import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'

const API = 'http://127.0.0.1:8000'

export default function HallPage() {
  const { sessionId } = useParams()
  const navigate = useNavigate()
  const [session, setSession] = useState(null)
  const [seats, setSeats] = useState([])
  const [selected, setSelected] = useState([])

  useEffect(() => {
    fetch(`${API}/api/hall/${sessionId}/`)
      .then(r => r.json())
      .then(data => {
        setSession(data.session)
        setSeats(data.seats)
      })
  }, [sessionId])

  const rows = {}
  seats.forEach(seat => {
    if (!rows[seat.row]) rows[seat.row] = []
    rows[seat.row].push(seat)
  })

  const toggleSeat = (seat) => {
    if (seat.is_taken) return
    setSelected(prev =>
      prev.includes(seat.id) ? prev.filter(id => id !== seat.id) : [...prev, seat.id]
    )
  }

  const handleSubmit = () => {
    if (selected.length === 0) return
    navigate(`/session/${sessionId}/booking`, { state: { seatIds: selected } })
  }

  if (!session) return <p style={{textAlign:'center', padding:'2rem'}}>Загрузка...</p>

  return (
    <div className="page">
      <header className="page-header">
        <h1 className="page-header__title">Идём<span>в</span>кино</h1>
      </header>
      <main className="page-main">
        <div className="buying-scheme">
          <div className="buying-scheme__info">
            <p>{session.film.title}</p>
            <p>{session.hall.name} • {session.time_start.slice(0,5)} • {session.date}</p>
            <p>Обычное: {session.price_standard} руб. | VIP: {session.price_vip} руб.</p>
          </div>
          <div className="buying-scheme__legend">
            <span className="legend-item legend-item_free">Свободно</span>
            <span className="legend-item legend-item_taken">Занято</span>
            <span className="legend-item legend-item_selected">Выбрано</span>
            <span className="legend-item legend-item_vip">VIP</span>
          </div>
          <div className="buying-scheme__hall">
            <div className="buying-scheme__screen">Экран</div>
            {Object.entries(rows).map(([row, rowSeats]) => (
              <div key={row} className="buying-scheme__row">
                {rowSeats.map(seat => (
                  <span key={seat.id}
                    onClick={() => toggleSeat(seat)}
                    className={`buying-scheme__chair
                      ${seat.seat_type === 'vip' ? 'buying-scheme__chair_vip' : 'buying-scheme__chair_standart'}
                      ${seat.is_taken ? 'buying-scheme__chair_taken' : ''}
                      ${selected.includes(seat.id) ? 'buying-scheme__chair_selected' : ''}
                    `}
                  />
                ))}
              </div>
            ))}
          </div>
          <button className="buying-scheme__button"
            onClick={handleSubmit}
            disabled={selected.length === 0}>
            Забронировать
          </button>
        </div>
      </main>
    </div>
  )
}