import React, { useEffect, useState } from 'react';
import api from '../api/axios';

const MySubscription = () => {
    const [subscription, setSubscription] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        api.get('/subscriptions/my-subscription')
            .then(res => setSubscription(res.data))
            .catch(() => setSubscription(null)) // 404 if no subscription
            .finally(() => setLoading(false));
    }, []);

    if (loading) return <div>Loading...</div>;

    if (!subscription) {
        return (
            <div className="bg-white p-6 rounded shadow">
                <h2 className="text-xl font-bold mb-2">No Active Subscription</h2>
                <p>You are currently not subscribed to any plan.</p>
            </div>
        );
    }

    return (
        <div className="bg-white p-6 rounded shadow max-w-lg">
            <h1 className="text-2xl font-bold mb-4">My Subscription</h1>
            <div className="space-y-2">
                <p><span className="font-semibold">Plan ID:</span> {subscription.plan_id}</p>
                <p><span className="font-semibold">Status:</span> <span className="text-green-600 capitalize">{subscription.status}</span></p>
                <p><span className="font-semibold">Start Date:</span> {new Date(subscription.start_date).toLocaleDateString()}</p>
                {subscription.end_date && <p><span className="font-semibold">Renews:</span> {new Date(subscription.end_date).toLocaleDateString()}</p>}
            </div>
            <button className="mt-6 text-red-500 hover:underline">Cancel Subscription</button>
        </div>
    );
};

export default MySubscription;
