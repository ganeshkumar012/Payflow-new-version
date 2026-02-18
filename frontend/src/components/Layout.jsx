import React from 'react';
import Sidebar from './Sidebar';
import { useAuth } from '../context/AuthContext';
import { Navigate, Outlet } from 'react-router-dom';

const Layout = () => {
    const { user, loading } = useAuth();

    if (loading) return <div className="flex items-center justify-center h-screen">Loading...</div>;
    if (!user) return <Navigate to="/" />;

    return (
        <div className="flex">
            <Sidebar />
            <div className="flex-1 bg-gray-50 p-8 min-h-screen overflow-y-auto">
                <Outlet />
            </div>
        </div>
    );
};

export default Layout;
