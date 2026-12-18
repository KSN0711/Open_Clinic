import React from 'react'
import { createRoot } from 'react-dom/client'
import './style.css'

function App() {
  return (
    <main className="shell">
      <header className="topbar">
        <a className="brand" href="#home" aria-label="OpenClinic home"><span className="brand-mark">+</span> OpenClinic</a>
        <span className="status"><i /> Foundation preview</span>
      </header>
      <section className="welcome">
        <p className="eyebrow">OPEN-SOURCE CLINIC OPERATIONS</p>
        <h1>More time for care.<br /><span>Less time on paperwork.</span></h1>
        <p className="intro">A simple, privacy-conscious workspace for independent doctors and small clinics. OpenClinic is being built in the open, one dependable workflow at a time.</p>
        <div className="actions"><a className="primary" href="http://localhost:8000/docs" target="_blank" rel="noreferrer">Explore API <span>↗</span></a><a className="secondary" href="https://github.com" target="_blank" rel="noreferrer">Project source</a></div>
      </section>
      <section className="grid" aria-label="Development milestones">
        <article><span className="number">01</span><h2>Clinic setup</h2><p>Create a clinic and its first administrator account.</p><span className="tag done">API foundation started</span></article>
        <article><span className="number">02</span><h2>Patient records</h2><p>Build a secure, searchable patient registry and visit history.</p><span className="tag planned">Next milestone</span></article>
        <article><span className="number">03</span><h2>Appointments</h2><p>Manage provider schedules, bookings and the daily queue.</p><span className="tag planned">Planned</span></article>
      </section>
      <footer>OpenClinic is early-stage software. Do not use it with real patient information.</footer>
    </main>
  )
}

createRoot(document.getElementById('root')!).render(<React.StrictMode><App /></React.StrictMode>)
