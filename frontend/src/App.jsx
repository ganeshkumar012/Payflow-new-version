import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { AuthProvider } from './context/AuthContext'
import Layout from './components/Layout'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import Plans from './pages/Plans'
import MySubscription from './pages/MySubscription'
import Payments from './pages/Payments'
import Invoices from './pages/Invoices'
import AdminPanel from './pages/AdminPanel'

function App() {
    return (
        <AuthProvider>
            <Router>
                <Routes>
                    <Route path="/" element={<Login />} />
                    <Route path="/register" element={<Register />} />

                    <Route element={<Layout />}>
                        <Route path="/dashboard" element={<Dashboard />} />
                        <Route path="/plans" element={<Plans />} />
                        <Route path="/my-subscription" element={<MySubscription />} />
                        <Route path="/payments" element={<Payments />} />
                        <Route path="/invoices" element={<Invoices />} />
                        <Route path="/admin" element={<AdminPanel />} />
                    </Route>

                </Routes>
            </Router>
        </AuthProvider>
    )
}

export default App
