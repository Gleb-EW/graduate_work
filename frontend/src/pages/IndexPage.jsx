import { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'

const API = 'http://127.0.0.1:8000'

function formatDate(d) {
  return d.toISOString().split('T')[0]
}

export default function IndexPage() {
  const [days, setDays] = useState([])
  const [selectedDate, setSelectedDate] = useState(formatDate(new Date()))
  const [films, setFilms] = useState([])
  const navigate = useNavigate()

  useEffect(() => {
    const weekdays = ['Вс', 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб']
    const today = new Date()
    const d = []
    for (let i = 0; i < 7; i++) {
      const day = new Date(today)
      day.setDate(today.getDate() + i)
      d.push({
        date: formatDate(day),
        weekday: weekdays[day.getDay()],
        isToday: i === 0,
        isWeekend: day.getDay() === 0 || day.getDay() === 6,
      })
    }
    setDays(d)
  }, [])

  useEffect(() => {
    fetch(`${API}/api/sessions/?date=${selectedDate}`)
      .then(r => r.json())
      .then(data => {
        const filmsMap = {}
        data.forEach(session => {
          const fid = session.film.id
          if (!filmsMap[fid]) {
            filmsMap[fid] = { ...session.film, sessions: [] }
          }
          filmsMap[fid].sessions.push(session)
        })
        setFilms(Object.values(filmsMap))
      })
  }, [selectedDate])

  return (
    <div className="page">
      <header className="page-header">
        <h1 className="page-header__title">Идём<span>в</span>кино</h1>
      </header>

      <nav className="page-nav">
        <ul className="page-nav__list" style={{display:'flex', listStyle:'none', padding:0, margin:0}}>
          {days.map(day => (
            <li key={day.date}
              className={`page-nav__item ${day.isWeekend ? 'page-nav__item_weekend' : ''} ${day.date === selectedDate ? 'page-nav__item_chosen' : ''}`}
              onClick={() => setSelectedDate(day.date)}
            >
              <span className="page-nav__day">{day.isToday ? 'Сегодня' : day.weekday}</span>
              <span className="page-nav__date">{day.date.split('-')[2]}</span>
            </li>
          ))}
        </ul>
      </nav>

      <main className="page-main">
        {films.length === 0 && <p style={{textAlign:'center', padding:'2rem'}}>Нет сеансов на эту дату</p>}
        {films.map(film => (
          <section key={film.id} className="movie">
            <div className="movie__info">
              <div className="movie__poster">
                <img className="movie__poster-image" alt={film.title}
                  src={film.poster ? `${API}${film.poster}` : `${API}/static/client/i/poster1.jpg`} />
              </div>
              <div className="movie__description">
                <h2 className="movie__title">{film.title}</h2>
                <p className="movie__synopsis">{film.description}</p>
              </div>
            </div>
            <div className="movie__seances">
              {film.sessions.map(session => (
                <button key={session.id} className="movie__seance"
                  onClick={() => navigate(`/session/${session.id}/hall`)}>
                  {session.time_start.slice(0, 5)}
                </button>
              ))}
            </div>
          </section>
        ))}
      </main>
    </div>
  )
}