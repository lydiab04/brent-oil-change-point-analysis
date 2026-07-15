import React, { useState, useEffect } from 'react';
import { AreaChart, Area, XAxis, YAxis, Tooltip, ResponsiveContainer, ReferenceLine } from 'recharts';
import './Dashboard.css'; // Build accompanying dashboard styles

export default function Dashboard() {
  const [priceData, setPriceData] = useState({ dates: [], prices: [], volatility: [] });
  const [events, setEvents] = useState([]);
  const [changePoints, setChangePoints] = useState([]);
  const [selectedEvent, setSelectedEvent] = useState(null);
  const [loading, setLoading] = useState(true);

  // Fetch API endpoints on initialization
  useEffect(() => {
    Promise.all([
      fetch('http://localhost:5000/api/prices').then(res => res.json()),
      fetch('http://localhost:5000/api/events').then(res => res.json()),
      fetch('http://localhost:5000/api/changepoints').then(res => res.json())
    ])
    .then(([prices, rawEvents, cps]) => {
      // Reformat price timeline for Recharts integration
      const formattedPrices = prices.dates.map((date, idx) => ({
        date,
        price: parseFloat(prices.prices[idx].toFixed(2)),
        volatility: parseFloat((prices.volatility[idx] * 100).toFixed(2)) // Percent format
      }));
      setPriceData(formattedPrices);
      setEvents(rawEvents);
      setChangePoints(cps);
      setLoading(false);
    })
    .catch(err => console.error("Error connecting to Flask backend:", err));
  }, []);

  if (loading) {
    return <div className="loading-state">Loading Birhan Energies Market Analytics Engine...</div>;
  }

  const activeChangePoint = changePoints.find(cp => cp.event === selectedEvent?.Event);

  return (
    <div className="dashboard-container">
      <header className="dashboard-header">
        <h1>Birhan Energies</h1>
        <p>Interactive Brent Crude Oil Bayesian Change Point Analytics Suite</p>
      </header>

      {/* KPI Cards section based on selected change point context */}
      <section className="kpi-grid">
        <div className="kpi-card">
          <h3>Market State</h3>
          <p className="kpi-value">{selectedEvent ? selectedEvent.Category : "Baseline Study"}</p>
          <span className="kpi-label">Current Focus Mode</span>
        </div>
        <div className="kpi-card">
          <h3>Structural Pre-Mean</h3>
          <p className="kpi-value">
            {activeChangePoint ? `$${activeChangePoint.pre_mean_price}` : "$64.31"}
          </p>
          <span className="kpi-label">USD per Barrel</span>
        </div>
        <div className="kpi-card">
          <h3>Structural Post-Mean</h3>
          <p className="kpi-value">
            {activeChangePoint ? `$${activeChangePoint.post_mean_price}` : "Regime Delineated"}
          </p>
          <span className="kpi-label">Calculated Shift Endpoint</span>
        </div>
        <div className="kpi-card highlight">
          <h3>Regime Magnitude Change</h3>
          <p className="kpi-value negative">
            {activeChangePoint ? `${activeChangePoint.percent_change}%` : "MCMC Active"}
          </p>
          <span className="kpi-label">Bayesian Quantitative Shift</span>
        </div>
      </section>

      <div className="dashboard-workspace">
        {/* Recharts Historical Timeline Visualization */}
        <div className="chart-panel">
          <h2>Brent Crude Oil Price & Volatility Index</h2>
          <div style={{ width: '100%', height: 400 }}>
            <ResponsiveContainer>
              <AreaChart data={priceData} margin={{ top: 10, right: 30, left: 0, bottom: 0 }}>
                <defs>
                  <linearGradient id="colorPrice" x1="0" y1="0" x2="0" y2="1">
                    <stop offset="5%" stopColor="#8884d8" stopOpacity={0.8}/>
                    <stop offset="95%" stopColor="#8884d8" stopOpacity={0}/>
                  </linearGradient>
                </defs>
                <XAxis dataKey="date" />
                <YAxis label={{ value: 'USD / Barrel', angle: -90, position: 'insideLeft' }} />
                <Tooltip />
                <Area type="monotone" dataKey="price" stroke="#8884d8" fillOpacity={1} fill="url(#colorPrice)" />
                {selectedEvent && (
                  <ReferenceLine x={selectedEvent.Date} stroke="#d9534f" strokeWidth={2} label="Selected Event" />
                )}
              </AreaChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Interactive Event Selector Side-Panel */}
        <div className="events-panel">
          <h2>Geopolitical Impact Log</h2>
          <div className="events-list">
            {events.map((evt, idx) => (
              <div 
                key={idx} 
                className={`event-item ${selectedEvent?.Event === evt.Event ? 'active' : ''}`}
                onClick={() => setSelectedEvent(evt)}
              >
                <h4>{evt.Date}</h4>
                <p><strong>{evt.Event}</strong></p>
                <p className="event-desc">{evt.Impact_Description}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}