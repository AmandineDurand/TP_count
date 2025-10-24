import { useState, useEffect } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'

function App() {
  const [count, setCount] = useState<number | null>(null)

  useEffect(() => {
    // Récupère la valeur actuelle du compteur au chargement de la page
    fetch('/count')
      .then((response) => response.json())
      .then((data) => {
        setCount(data.count_number);
      })
      .catch((error) => {
        console.error('Erreur lors de la récupération du count:', error);
      });
  }, []);

  return (
    <>
      <div>
        <a href="https://vite.dev" target="_blank">
          <img src={viteLogo} className="logo" alt="Vite logo" />
        </a>
        <a href="https://react.dev" target="_blank">
          <img src={reactLogo} className="logo react" alt="React logo" />
        </a>
      </div>
      <h1>Vite + React</h1>
      <div className="card">
        <button
          onClick={async () => {
            try {
              const response = await fetch('/count/increment', { method: 'POST' });
              const data = await response.json();
              setCount(data.count_number);
            } catch (error) {
              console.error('Erreur lors de l\'incrémentation du count:', error);
            }
          }}
        >
          count is {count !== null ? count : 'Chargement...'}
        </button>
        <p>
          Edit <code>src/App.tsx</code> and save to test HMR
        </p>
      </div>
      <p className="read-the-docs">
        Click on the Vite and React logos to learn more
      </p>
    </>
  )
}

export default App


