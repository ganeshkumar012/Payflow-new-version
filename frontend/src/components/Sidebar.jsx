import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Sidebar = () => {
    const { user, logout } = useAuth();
    const location = useLocation();

    const isActive = (path) => location.pathname === path ? 'bg-gray-700' : '';

    return (
        <div className="w-64 bg-gray-900 text-white min-h-screen flex flex-col">
            <div className="p-4 text-2xl font-bold border-b border-gray-700">PayFlow AI</div>

            <div className="p-4 border-b border-gray-800">
                <p className="text-sm text-gray-400">Welcome,</p>
                <p className="font-semibold">{user?.username}</p>
                <span className="text-xs bg-blue-600 px-2 py-0.5 rounded text-white capitalize">{user?.role}</span>
            </div>

            <nav className="flex-1 p-4 space-y-2">
                <Link to="/dashboard" className={`block p-2 rounded hover:bg-gray-800 ${isActive('/dashboard')}`}>Dashboard</Link>
                <Link to="/plans" className={`block p-2 rounded hover:bg-gray-800 ${isActive('/plans')}`}>Subscription Plans</Link>
                <Link to="/my-subscription" className={`block p-2 rounded hover:bg-gray-800 ${isActive('/my-subscription')}`}>My Subscription</Link>
                <Link to="/payments" className={`block p-2 rounded hover:bg-gray-800 ${isActive('/payments')}`}>Payments History</Link>
                <Link to="/invoices" className={`block p-2 rounded hover:bg-gray-800 ${isActive('/invoices')}`}>Invoices</Link>

                {user?.role === 'admin' && (
                    <>
                        <div className="mt-4 text-xs text-gray-500 uppercase">Admin</div>
                        <Link to="/admin" className={`block p-2 rounded hover:bg-gray-800 ${isActive('/admin')}`}>Admin Panel</Link>
                    </>
                )}
            </nav>

            <div className="p-4 border-t border-gray-700">
                <button onClick={logout} className="w-full text-left p-2 hover:text-red-400">Logout</button>
            </div>
        </div>
    );
};

export default Sidebar;
