import React, { useEffect, useState } from 'react';
import api from '../api/axios';
import { useNavigate } from 'react-router-dom';

const Plans = () => {
    const [plans, setPlans] = useState([]);
    const navigate = useNavigate();

    useEffect(() => {
        api.get('/subscriptions/plans').then(res => setPlans(res.data)).catch(console.error);
    }, []);

    const handleSubscribe = async (planId, price) => {
        try {
            // In a real flow, redirect to payment page or stripe checkout
            // Here we just simulate a payment immediately
            const paymentRes = await api.post('/payments/process', {
                amount: price,
                currency: 'usd'
            });

            if (paymentRes.status === 200) {
                await api.post('/subscriptions/subscribe', { plan_id: planId });
                alert('Subscribed successfully!');
                navigate('/dashboard');
            }
        } catch (error) {
            console.error(error);
            alert('Failed to subscribe');
        }
    };

    return (
        <div>
            <h1 className="text-3xl font-bold mb-6">Subscription Plans</h1>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                {plans.map(plan => (
                    <div key={plan._id} className="bg-white p-6 rounded shadow border border-gray-200">
                        <h2 className="text-xl font-bold mb-2">{plan.name}</h2>
                        <p className="text-3xl font-bold text-blue-600 mb-4">${plan.price}<span className="text-sm text-gray-500">/{plan.interval}</span></p>
                        <ul className="mb-6 space-y-2">
                            {plan.features.map((feature, idx) => (
                                <li key={idx} className="flex items-center text-gray-600">
                                    <span className="mr-2 text-green-500">✓</span>
                                    {feature}
                                </li>
                            ))}
                        </ul>
                        <button
                            onClick={() => handleSubscribe(plan._id, plan.price)}
                            className="w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700 transition"
                        >
                            Subscribe
                        </button>
                    </div>
                ))}
            </div>
        </div>
    );
};

export default Plans;
