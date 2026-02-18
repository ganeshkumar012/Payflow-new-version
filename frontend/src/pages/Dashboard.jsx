import React, { useEffect, useState } from 'react';
import { useAuth } from '../context/AuthContext';
import api from '../api/axios';
import { BarChart, Bar, XAxis, YAxis, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const Dashboard = () => {
    const { user } = useAuth();
    const [stats, setStats] = useState(null);

    useEffect(() => {
        if (user.role === 'admin') {
            api.get('/admin/stats').then(res => setStats(res.data)).catch(console.error);
        }
    }, [user]);

    const data = [
        { name: 'Jan', revenue: 4000 },
        { name: 'Feb', revenue: 3000 },
        { name: 'Mar', revenue: 2000 },
        { name: 'Apr', revenue: 2780 },
        { name: 'May', revenue: 1890 },
        { name: 'Jun', revenue: 2390 },
    ];

    return (
        <div>
            <h1 className="text-3xl font-bold mb-6">Dashboard</h1>

            {user.role === 'admin' && stats && (
                <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
                    <div className="bg-white p-6 rounded shadow">
                        <h3 className="text-gray-500 text-sm">Total Revenue</h3>
                        <p className="text-2xl font-bold">${stats.total_revenue}</p>
                    </div>
                    <div className="bg-white p-6 rounded shadow">
                        <h3 className="text-gray-500 text-sm">Active Subscriptions</h3>
                        <p className="text-2xl font-bold">{stats.active_subscriptions}</p>
                    </div>
                    <div className="bg-white p-6 rounded shadow">
                        <h3 className="text-gray-500 text-sm">Churn Rate</h3>
                        <p className="text-2xl font-bold">{stats.churn_rate}%</p>
                    </div>
                </div>
            )}

            {user.role === 'customer' && (
                <div className="bg-white p-6 rounded shadow mb-8">
                    <h2 className="text-xl font-bold mb-2">Welcome Back, {user.username}!</h2>
                    <p className="text-gray-600">Manage your subscription and view your payment history.</p>
                </div>
            )}

            <div className="bg-white p-6 rounded shadow">
                <h3 className="text-lg font-bold mb-4">Revenue Overview (Mock Data)</h3>
                <div className="h-64">
                    <ResponsiveContainer width="100%" height="100%">
                        <BarChart data={data}>
                            <XAxis dataKey="name" />
                            <YAxis />
                            <Tooltip />
                            <Legend />
                            <Bar dataKey="revenue" fill="#3b82f6" />
                        </BarChart>
                    </ResponsiveContainer>
                </div>
            </div>
        </div>
    );
};

export default Dashboard;
