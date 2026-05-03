import React from 'react';
import ReactDOM from 'react-dom/client';
import TrafficSim from './TrafficSim';
import 'antd/dist/reset.css'; // Important pour le style Ant Design

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <TrafficSim />
  </React.StrictMode>
);