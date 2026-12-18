
import './App.css'
import logo from './assets/logo.png'

function App() {
  return (
    <main className="app-container">

      {/* Navigation Bar */}
      <nav className="navbar">
        <div className="brand">
          <img src={logo} alt="Vexora AI Logo" className="brand-logo" />
        </div>

        <div className="nav-links">
          <a href="#home">Home</a>
          <a href="#features">Features</a>
          <a href="#about">About</a>
        </div>

        <button className="nav-button">
          Get Started
        </button>
      </nav>

      {/* Main Hero Section */}
      <section className="hero-section" id="home">

        <span className="hero-tag">
          AI POWERED SPEECH TECHNOLOGY
        </span>

        <h1>
          Turn your voice
          <br />
          into <span>text.</span>
        </h1>

        <p>
          Convert speech into accurate text using
          advanced AI-powered transcription.
        </p>

        <button className="primary-button">
          Start Transcribing
        </button>

        <div className="hero-caption">
          SMARTER COMMUNICATION WITH VEXORA AI
        </div>

      </section>

    </main>
  )
}

export default App
