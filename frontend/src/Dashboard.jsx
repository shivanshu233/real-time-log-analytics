import React, { useState, useEffect } from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, PieChart, Pie, Cell, ResponsiveContainer } from 'recharts';

const Dashboard = () => {
    const [analyticsData, setAnalyticsData] = useState({
        top_ips: {},
        status_codes: {},
        top_urls: {},
    });

    useEffect(() => {
        const ws = new WebSocket('ws://localhost:8000/ws');

        ws.onopen = () => {
            console.log('WebSocket connection established.');
        };

        ws.onmessage = (event) => {
            const data = JSON.parse(event.data);
            setAnalyticsData(data);
        };

        ws.onclose = () => {
            console.log('WebSocket connection closed.');
        };

        ws.onerror = (error) => {
            console.error('WebSocket error:', error);
        };

        return () => {
            ws.close();
        };
    }, []);

    // --- Data Transformation for Recharts ---

    const topIpsData = Object.entries(analyticsData.top_ips).map(([name, count]) => ({
        name,
        count,
    }));

    const statusCodesData = Object.entries(analyticsData.status_codes).map(([name, value]) => ({
        name,
        value,
    }));
    
    const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884d8', '#82ca9d', '#ffc658'];


    return (
        <div className="dashboard-grid">
            <div className="chart-container">
                <h2>Top IP Addresses</h2>
                <ResponsiveContainer width="100%" height={300}>
                    {topIpsData.length > 0 ? (
                        <BarChart data={topIpsData} margin={{ top: 5, right: 30, left: 20, bottom: 5 }}>
                            <CartesianGrid strokeDasharray="3 3" />
                            <XAxis dataKey="name" />
                            <YAxis />
                            <Tooltip />
                            <Legend />
                            <Bar dataKey="count" fill="#8884d8" />
                        </BarChart>
                    ) : (
                        <p>No data for Top IPs yet.</p>
                    )}
                </ResponsiveContainer>
            </div>

            <div className="chart-container">
                <h2>HTTP Status Codes</h2>
                <ResponsiveContainer width="100%" height={300}>
                    {statusCodesData.length > 0 ? (
                        <PieChart>
                            <Pie
                                data={statusCodesData}
                                cx="50%"
                                cy="50%"
                                labelLine={false}
                                outerRadius={80}
                                fill="#8884d8"
                                dataKey="value"
                                nameKey="name"
                                label
                            >
                                {statusCodesData.map((entry, index) => (
                                    <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                                ))}
                            </Pie>
                            <Tooltip />
                            <Legend />
                        </PieChart>
                    ) : (
                        <p>No data for Status Codes yet.</p>
                    )}
                </ResponsiveContainer>
            </div>

            <div className="table-container">
                <h2>Most Requested URLs</h2>
                {Object.keys(analyticsData.top_urls).length > 0 ? (
                    <table>
                        <thead>
                            <tr>
                                <th>URL</th>
                                <th>Requests</th>
                            </tr>
                        </thead>
                        <tbody>
                            {Object.entries(analyticsData.top_urls).map(([url, count]) => (
                                <tr key={url}>
                                    <td>{url}</td>
                                    <td>{count}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                ) : (
                    <p>No data for Top URLs yet.</p>
                )}
            </div>
        </div>
    );
};

export default Dashboard;