import React from 'react';
import { createRoot } from 'react-dom/client';
import TrafficSim from './TrafficSim';

const container = document.getElementById('root');
const root = createRoot(container);
root.render(<TrafficSim />);