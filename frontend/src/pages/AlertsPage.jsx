// Alerts page component
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import { threatService } from '../services/api';
import { Bell, CheckCircle } from 'lucide-react';

export default function AlertsPage({ user, onLogout }) {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [page, setPage] = useState(0);

  useEffect(() => {
    fetchAlerts();
  }, [page]);

  const fetchAlerts = async () => {
    try {
      setLoading(true);
      const response = await threatService.getAlerts(page * 10, 10);
      setAlerts(response.data);
      setError('');
    } catch (err) {
      setError('Failed to load alerts');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleAcknowledgeAlert = async (alertId) => {
    try {
      await threatService.acknowledgeAlert(alertId);
      setAlerts(alerts.map(a => a.id === alertId ? { ...a, is_acknowledged: true } : a));
    } catch (err) {
      setError('Failed to acknowledge alert');
    }
  };

  const getSeverityColor = (severity) => {
    switch (severity) {
      case 'critical':
        return 'bg-red-500 bg-opacity-20 text-red-400';
      case 'high':
        return 'bg-orange-500 bg-opacity-20 text-orange-400';
      case 'medium':
        return 'bg-yellow-500 bg-opacity-20 text-yellow-400';
      default:
        return 'bg-blue-500 bg-opacity-20 text-blue-400';
    }
  };

  return (
    <div className="bg-gray-900 min-h-screen">
      <Navbar user={user} onLogout={onLogout} />

      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-white mb-8">Security Alerts</h1>

        {error && (
          <div className="bg-red-500 bg-opacity-10 border border-red-500 text-red-400 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        {loading ? (
          <div className="flex items-center justify-center h-96">
            <div className="text-white text-xl">Loading alerts...</div>
          </div>
        ) : (
          <>
            <div className="grid gap-4">
              {alerts.length > 0 ? (
                alerts.map((alert) => (
                  <div key={alert.id} className={`card p-4 border-l-4 ${
                    alert.severity === 'critical' ? 'border-l-red-500' :
                    alert.severity === 'high' ? 'border-l-orange-500' :
                    alert.severity === 'medium' ? 'border-l-yellow-500' :
                    'border-l-blue-500'
                  }`}>
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center space-x-3 mb-2">
                          <Bell className="w-5 h-5 text-yellow-500" />
                          <h3 className="text-white font-semibold">{alert.message}</h3>
                          <span className={`px-2 py-1 rounded text-xs font-medium ${getSeverityColor(alert.severity)}`}>
                            {alert.severity.toUpperCase()}
                          </span>
                        </div>

                        <div className="grid grid-cols-2 md:grid-cols-5 gap-4 mt-3">
                          <div>
                            <p className="text-gray-400 text-xs">Source IP</p>
                            <p className="text-white font-mono text-sm">{alert.source_ip}</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-xs">Destination IP</p>
                            <p className="text-white font-mono text-sm">{alert.destination_ip}</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-xs">Attack Type</p>
                            <p className="text-white text-sm uppercase font-medium">{alert.attack_type}</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-xs">Threat Score</p>
                            <p className="text-white text-sm font-bold">{(alert.threat_score * 100).toFixed(0)}%</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-xs">Time</p>
                            <p className="text-white text-sm">{new Date(alert.created_at).toLocaleTimeString()}</p>
                          </div>
                        </div>
                      </div>

                      {!alert.is_acknowledged ? (
                        <button
                          onClick={() => handleAcknowledgeAlert(alert.id)}
                          className="ml-4 px-3 py-1 bg-yellow-600 hover:bg-yellow-700 text-white rounded text-sm transition-colors whitespace-nowrap flex items-center space-x-1"
                        >
                          <Bell className="w-4 h-4" />
                          <span>Acknowledge</span>
                        </button>
                      ) : (
                        <div className="ml-4 px-3 py-1 bg-green-500 bg-opacity-20 text-green-400 rounded text-sm flex items-center space-x-1 whitespace-nowrap">
                          <CheckCircle className="w-4 h-4" />
                          <span>Acknowledged</span>
                        </div>
                      )}
                    </div>
                  </div>
                ))
              ) : (
                <div className="card p-12 text-center">
                  <p className="text-gray-400 text-lg">No alerts</p>
                </div>
              )}
            </div>

            {/* Pagination */}
            <div className="flex justify-between items-center mt-8">
              <button
                onClick={() => setPage(Math.max(0, page - 1))}
                disabled={page === 0}
                className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
              >
                Previous
              </button>
              <span className="text-gray-400">Page {page + 1}</span>
              <button
                onClick={() => setPage(page + 1)}
                disabled={alerts.length < 10}
                className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
              >
                Next
              </button>
            </div>
          </>
        )}
      </div>
    </div>
  );
}
