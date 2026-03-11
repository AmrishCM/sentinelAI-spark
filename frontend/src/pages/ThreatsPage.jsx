// Threats page component
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import { threatService } from '../services/api';
import { AlertTriangle, CheckCircle } from 'lucide-react';

export default function ThreatsPage({ user, onLogout }) {
  const [threats, setThreats] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [page, setPage] = useState(0);

  useEffect(() => {
    fetchThreats();
  }, [page]);

  const fetchThreats = async () => {
    try {
      setLoading(true);
      const response = await threatService.getThreats(page * 10, 10);
      setThreats(response.data);
      setError('');
    } catch (err) {
      setError('Failed to load threats');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleResolveThreat = async (threatId) => {
    try {
      await threatService.resolveThreat(threatId);
      setThreats(threats.map(t => t.id === threatId ? { ...t, is_resolved: true } : t));
    } catch (err) {
      setError('Failed to resolve threat');
    }
  };

  return (
    <div className="bg-gray-900 min-h-screen">
      <Navbar user={user} onLogout={onLogout} />

      <div className="max-w-7xl mx-auto px-4 py-8">
        <h1 className="text-3xl font-bold text-white mb-8">Detected Threats</h1>

        {error && (
          <div className="bg-red-500 bg-opacity-10 border border-red-500 text-red-400 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        {loading ? (
          <div className="flex items-center justify-center h-96">
            <div className="text-white text-xl">Loading threats...</div>
          </div>
        ) : (
          <>
            <div className="grid gap-6">
              {threats.length > 0 ? (
                threats.map((threat) => (
                  <div key={threat.id} className="card p-6 hover:border-gray-600 transition-all">
                    <div className="flex items-start justify-between">
                      <div className="flex-1">
                        <div className="flex items-center space-x-3 mb-3">
                          <AlertTriangle className={`w-6 h-6 ${
                            threat.severity === 'critical' ? 'text-red-500' :
                            threat.severity === 'high' ? 'text-orange-500' :
                            threat.severity === 'medium' ? 'text-yellow-500' :
                            'text-blue-500'
                          }`} />
                          <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                            threat.severity === 'critical' ? 'bg-red-500 bg-opacity-20 text-red-400' :
                            threat.severity === 'high' ? 'bg-orange-500 bg-opacity-20 text-orange-400' :
                            threat.severity === 'medium' ? 'bg-yellow-500 bg-opacity-20 text-yellow-400' :
                            'bg-blue-500 bg-opacity-20 text-blue-400'
                          }`}>
                            {threat.severity.toUpperCase()}
                          </span>
                          <span className="text-gray-400 text-sm ml-auto">
                            {new Date(threat.created_at).toLocaleString()}
                          </span>
                        </div>

                        <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                          <div>
                            <p className="text-gray-400 text-sm">Source IP</p>
                            <p className="text-white font-mono">{threat.source_ip}</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-sm">Destination IP</p>
                            <p className="text-white font-mono">{threat.destination_ip}</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-sm">Attack Type</p>
                            <p className="text-white uppercase font-medium">{threat.attack_type}</p>
                          </div>
                          <div>
                            <p className="text-gray-400 text-sm">Threat Score</p>
                            <p className="text-white font-bold">{(threat.threat_score * 100).toFixed(0)}%</p>
                          </div>
                        </div>

                        <p className="text-gray-400 text-sm mb-4">{threat.description}</p>

                        <div className="flex space-x-4">
                          <div>
                            <p className="text-gray-400 text-xs">Anomaly Score</p>
                            <div className="w-32 bg-gray-700 rounded-full h-2 mt-1">
                              <div
                                className="bg-blue-500 h-2 rounded-full"
                                style={{ width: `${threat.anomaly_score * 100}%` }}
                              />
                            </div>
                          </div>
                          <div>
                            <p className="text-gray-400 text-xs">Confidence</p>
                            <div className="w-32 bg-gray-700 rounded-full h-2 mt-1">
                              <div
                                className="bg-green-500 h-2 rounded-full"
                                style={{ width: `${threat.confidence * 100}%` }}
                              />
                            </div>
                          </div>
                        </div>
                      </div>

                      {!threat.is_resolved && (
                        <button
                          onClick={() => handleResolveThreat(threat.id)}
                          className="ml-4 px-4 py-2 bg-green-600 hover:bg-green-700 text-white rounded-lg transition-colors flex items-center space-x-2"
                        >
                          <CheckCircle className="w-5 h-5" />
                          <span>Resolve</span>
                        </button>
                      )}
                      {threat.is_resolved && (
                        <div className="ml-4 px-4 py-2 bg-green-500 bg-opacity-20 text-green-400 rounded-lg flex items-center space-x-2">
                          <CheckCircle className="w-5 h-5" />
                          <span>Resolved</span>
                        </div>
                      )}
                    </div>
                  </div>
                ))
              ) : (
                <div className="card p-12 text-center">
                  <p className="text-gray-400 text-lg">No threats detected</p>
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
                disabled={threats.length < 10}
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
