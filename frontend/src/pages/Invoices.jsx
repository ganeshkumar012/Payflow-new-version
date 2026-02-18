import React, { useEffect, useState } from 'react';
import api from '../api/axios';

const Invoices = () => {
    const [invoices, setInvoices] = useState([]);

    useEffect(() => {
        api.get('/invoices/')
            .then(res => setInvoices(res.data))
            .catch(console.error);
    }, []);

    const handleDownload = (invoiceId) => {
        // Mock download
        alert(`Downloading invoice ${invoiceId}...`);
    };

    return (
        <div>
            <h1 className="text-3xl font-bold mb-6">Invoices</h1>
            <div className="bg-white rounded shadow overflow-hidden">
                <table className="min-w-full">
                    <thead className="bg-gray-50">
                        <tr>
                            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Date</th>
                            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Amount</th>
                            <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase tracking-wider">Download</th>
                        </tr>
                    </thead>
                    <tbody className="bg-white divide-y divide-gray-200">
                        {invoices.map(invoice => (
                            <tr key={invoice._id}>
                                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                    {new Date(invoice.created_at).toLocaleDateString()}
                                </td>
                                <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                                    ${invoice.total}
                                </td>
                                <td className="px-6 py-4 whitespace-nowrap text-sm text-blue-600 cursor-pointer hover:underline" onClick={() => handleDownload(invoice._id)}>
                                    Download PDF
                                </td>
                            </tr>
                        ))}
                    </tbody>
                </table>
            </div>
        </div>
    );
};

export default Invoices;
