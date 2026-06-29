import React, { useEffect, useState } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend,
} from 'chart.js';
import { Line } from 'react-chartjs-2';
import axios from 'axios';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  Title,
  Tooltip,
  Legend
);

const Dashboard = () => {
  const [vitals, setVitals] = useState([]);

  useEffect(() => {
    const fetchVitals = async () => {
      try {
        // Assume backend is on port 8000
        const res = await axios.get('http://localhost:8000/vitals?limit=20');
        // Reverse so chronological order is left to right
        setVitals(res.data.reverse());
      } catch (err) {
        console.error('Failed to fetch vitals', err);
      }
    };

    fetchVitals();
    const interval = setInterval(fetchVitals, 30000); // refresh every 30s
    return () => clearInterval(interval);
  }, []);

  const labels = vitals.map(v => new Date(v.timestamp).toLocaleTimeString());

  const dataHR = {
    labels,
    datasets: [
      {
        label: 'Heart Rate (bpm)',
        data: vitals.map(v => v.heart_rate),
        borderColor: 'rgb(255, 99, 132)',
        backgroundColor: 'rgba(255, 99, 132, 0.5)',
      }
    ],
  };

  const dataSpO2 = {
    labels,
    datasets: [
      {
        label: 'SpO2 (%)',
        data: vitals.map(v => v.spo2),
        borderColor: 'rgb(53, 162, 235)',
        backgroundColor: 'rgba(53, 162, 235, 0.5)',
      }
    ],
  };

  const dataTemp = {
    labels,
    datasets: [
      {
        label: 'Temperature (C)',
        data: vitals.map(v => v.temperature),
        borderColor: 'rgb(255, 205, 86)',
        backgroundColor: 'rgba(255, 205, 86, 0.5)',
      }
    ],
  };

  return (
    <div style={{ padding: '20px', display: 'flex', flexDirection: 'column', gap: '30px' }}>
      <h2>Real-Time Vitals</h2>
      {vitals.length === 0 ? (
        <p>No data available yet...</p>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(300px, 1fr))', gap: '20px' }}>
          <div style={{ background: '#fff', padding: '15px', borderRadius: '8px', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' }}>
            <Line options={{ responsive: true, plugins: { title: { display: true, text: 'Heart Rate' } } }} data={dataHR} />
          </div>
          <div style={{ background: '#fff', padding: '15px', borderRadius: '8px', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' }}>
            <Line options={{ responsive: true, plugins: { title: { display: true, text: 'SpO2' } } }} data={dataSpO2} />
          </div>
          <div style={{ background: '#fff', padding: '15px', borderRadius: '8px', boxShadow: '0 2px 5px rgba(0,0,0,0.1)' }}>
            <Line options={{ responsive: true, plugins: { title: { display: true, text: 'Temperature' } } }} data={dataTemp} />
          </div>
        </div>
      )}
    </div>
  );
};

export default Dashboard;
