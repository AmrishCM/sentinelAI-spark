// Dashboard page component
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import { threatService } from '../services/api';
import { AlertCircle, TrendingUp, Shield, Activity } from 'lucide-react';
import {
  LineChart, Line, BarChart, Bar, PieChart, Pie, Cell,
  XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer
} from 'recharts';

export default function DashboardPage({ user, onLogout }) {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDashboardData();
    // Refresh every 30 seconds
    const interval = setInterval(fetchDashboardData, 30000);
    return () => clearInterval(interval);
  }, []);

  const fetchDashboardData = async () => {
    try {
      setLoading(true);
      const response = await threatService.getDashboardStats();
      setDashboardData(response.data);
      setError('');
    } catch (err) {
      setError('Failed to load dashboard data');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const COLORS = ['#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];

  if (loading && !dashboardData) {
    return (
      <div className="bg-gray-900 min-h-screen">
        <Navbar user={user} onLogout={onLogout} />
        <div className="flex items-center justify-center h-96">
          <div className="text-white text-xl">Loading dashboard...</div>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-gray-900 min-h-screen">
      <Navbar user={user} onLogout={onLogout} />

      <div className="max-w-7xl mx-auto px-4 py-8">
        {error && (
          <div className="bg-red-500 bg-opacity-10 border border-red-500 text-red-400 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        <h1 className="text-3xl font-bold text-white mb-8">Security Dashboard</h1>

        {dashboardData && (
          <>
            {/* Stats Cards */}
            <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
              {/* Total Threats */}
              <div className="card p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-gray-400 text-sm">Total Threats</p>
                    <p className="text-3xl font-bold text-white mt-2">
                      {dashboardData.total_threats_detected}
                    </p>
                  </div>
                  <Shield className="w-12 h-12 text-blue-500 opacity-50" />
                </div>
              </div>

              {/* Critical Threats */}
              <div className="card p-6 border-red-500">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-gray-400 text-sm">Critical</p>
                    <p className="text-3xl font-bold text-red-500">
                      {dashboardData.critical_threats_count}
                    </p>
                  </div>
                  <AlertCircle className="w-12 h-12 text-red-500 opacity-50" />
                </div>
              </div>

              {/* Top Attack Type */}
              <div className="card p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-gray-400 text-sm">Top Attack</p>
                    <p className="text-xl font-bold text-yellow-500 mt-2 uppercase">
                      {dashboardData.top_attack_type}
                    </p>
                  </div>
                  <TrendingUp className="w-12 h-12 text-yellow-500 opacity-50" />
                </div>
              </div>

              {/* System Status */}
              <div className="card p-6 border-green-500">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-gray-400 text-sm">System</p>
                    <p className="text-lg font-bold text-green-500 mt-2">Active</p>
                  </div>
                  <Activity className="w-12 h-12 text-green-500 opacity-50" />
                </div>
              </div>
            </div>

            {/* Charts */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
              {/* Attack Distribution Pie Chart */}
              <div className="card p-6">
                <h2 className="text-white font-bold mb-6">Attack Distribution</h2>
                {dashboardData.attack_distribution.length > 0 ? (
                  <ResponsiveContainer width="100%" height={300}>
                    <PieChart>
                      <Pie
                        data={dashboardData.attack_distribution}
                        dataKey="count"
                        nameKey="attack_type"
                        cx="50%"
                        cy="50%"
                        outerRadius={80}
                        label
                      >
                        {dashboardData.attack_distribution.map((entry, index) => (
                          <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                        ))}
                      </Pie>
                      <Tooltip formatter={(value) => `${value} threats`} />
                    </PieChart>
                  </ResponsiveContainer>
                ) : (
                  <div className="text-gray-400 text-center py-12">No threat data</div>
                )}
              </div>

              {/* Threat Timeline */}
              <div className="card p-6">
                <h2 className="text-white font-bold mb-6">Threat Timeline (24h)</h2>
                {dashboardData.threat_timeline.length > 0 ? (
                  <ResponsiveContainer width="100%" height={300}>
                    <LineChart data={dashboardData.threat_timeline}>
                      <CartesianGrid strokeDasharray="3 3" stroke="#374151" />
                      <XAxis stroke="#9ca3af" />
                      <YAxis stroke="#9ca3af" />
                      <Tooltip contentStyle={{ backgroundColor: '#1f2937' }} />
                      <Line type="monotone" dataKey="count" stroke="#3b82f6" strokeWidth={2} />
                    </LineChart>
                  </ResponsiveContainer>
                ) : (
                  <div className="text-gray-400 text-center py-12">No timeline data</div>
                )}
              </div>
            </div>

            {/* Latest Alerts */}
            <div className="card p-6 mb-8">
              <h2 className="text-white font-bold mb-6">Latest Alerts</h2>
              <div className="overflow-x-auto">
                <table className="w-full">
                  <thead>
                    <tr className="border-b border-gray-700">
                      <th className="text-left text-gray-400 py-3">Source IP</th>
                      <th className="text-left text-gray-400 py-3">Attack Type</th>
                      <th className="text-left text-gray-400 py-3">Severity</th>
                      <th className="text-left text-gray-400 py-3">Score</th>
                      <th className="text-left text-gray-400 py-3">Status</th>
                    </tr>
                  </thead>
                  <tbody>
                    {dashboardData.latest_alerts.length > 0 ? (
                      dashboardData.latest_alerts.slice(0, 5).map((alert) => (
                        <tr key={alert.id} className="border-b border-gray-700 hover:bg-gray-700 transition-colors">
                          <td className="text-gray-300 py-3 font-mono">{alert.source_ip}</td>
                          <td className="text-gray-300 py-3 uppercase">{alert.attack_type}</td>
                          <td className="py-3">
                            <span className={`px-3 py-1 rounded-full text-sm font-medium ${
                              alert.severity === 'critical' ? 'bg-red-500 bg-opacity-20 text-red-400' :
                              alert.severity === 'high' ? 'bg-orange-500 bg-opacity-20 text-orange-400' :
                              alert.severity === 'medium' ? 'bg-yellow-500 bg-opacity-20 text-yellow-400' :
                              'bg-blue-500 bg-opacity-20 text-blue-400'
                            }`}>
                              {alert.severity}
                            </span>
                          </td>
                          <td className="text-gray-300 py-3">{(alert.threat_score * 100).toFixed(0)}%</td>
                          <td className="py-3">
                            <span className={`px-3 py-1 rounded-full text-sm ${
                              alert.is_acknowledged ? 'bg-green-500 bg-opacity-20 text-green-400' :
                              'bg-red-500 bg-opacity-20 text-red-400'
                            }`}>
                              {alert.is_acknowledged ? 'Acknowledged' : 'New'}
                            </span>
                          </td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td colSpan="5" className="text-gray-400 text-center py-8">
                          No alerts
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            </div>

            {/* Suspicious IPs */}
            <div className="card p-6">
              <h2 className="text-white font-bold mb-6">Suspicious IP Addresses</h2>
              {dashboardData.suspicious_ips.length > 0 ? (
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {dashboardData.suspicious_ips.map((ip, index) => (
                    <div key={index} className="bg-gray-700 rounded p-3">
                      <p className="text-gray-300 font-mono text-center">{ip}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-gray-400 text-center py-8">No suspicious IPs detected</p>
              )}
            </div>
          </>
        )}
      </div>
    </div>
  );
}
