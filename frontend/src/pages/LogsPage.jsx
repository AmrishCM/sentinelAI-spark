// Network logs page component
import React, { useState, useEffect } from 'react';
import Navbar from '../components/Navbar';
import { logService } from '../services/api';
import { Upload, RefreshCw } from 'lucide-react';

export default function LogsPage({ user, onLogout }) {
  const [logs, setLogs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [error, setError] = useState('');
  const [page, setPage] = useState(0);

  useEffect(() => {
    fetchLogs();
  }, [page]);

  const fetchLogs = async () => {
    try {
      setLoading(true);
      const response = await logService.getLogs(page * 10, 10);
      setLogs(response.data);
      setError('');
    } catch (err) {
      setError('Failed to load logs');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleFileUpload = async (e) => {
    const file = e.target.files[0];
    if (!file) return;

    try {
      setUploading(true);
      const formData = new FormData();
      formData.append('file', file);

      // Parse CSV and upload
      const text = await file.text();
      const lines = text.trim().split('\n');
      const headers = lines[0].split(',').map(h => h.trim());

      const logsData = lines.slice(1).map(line => {
        const values = line.split(',');
        return {
          source_ip: values[headers.indexOf('source_ip')] || '0.0.0.0',
          destination_ip: values[headers.indexOf('destination_ip')] || '0.0.0.0',
          source_port: parseInt(values[headers.indexOf('source_port')]) || 0,
          destination_port: parseInt(values[headers.indexOf('destination_port')]) || 0,
          protocol: values[headers.indexOf('protocol')] || 'TCP',
          packet_size: parseInt(values[headers.indexOf('packet_size')]) || 0,
          connection_duration: parseFloat(values[headers.indexOf('connection_duration')]) || 0,
          login_attempts: parseInt(values[headers.indexOf('login_attempts')]) || 0,
          bytes_forward: parseInt(values[headers.indexOf('bytes_forward')]) || 0,
          bytes_backward: parseInt(values[headers.indexOf('bytes_backward')]) || 0
        };
      });

      await logService.uploadLogs(logsData);
      setError('');
      fetchLogs();
      alert('Logs uploaded and processed successfully!');
    } catch (err) {
      setError('Failed to upload logs: ' + err.message);
      console.error(err);
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="bg-gray-900 min-h-screen">
      <Navbar user={user} onLogout={onLogout} />

      <div className="max-w-7xl mx-auto px-4 py-8">
        <div className="flex items-center justify-between mb-8">
          <h1 className="text-3xl font-bold text-white">Network Logs</h1>
          <div className="flex space-x-4">
            <button
              onClick={fetchLogs}
              className="px-4 py-2 bg-blue-600 hover:bg-blue-700 text-white rounded-lg transition-colors flex items-center space-x-2"
            >
              <RefreshCw className="w-5 h-5" />
              <span>Refresh</span>
            </button>
            <label className="px-4 py-2 bg-green-600 hover:bg-green-700 text-white rounded-lg transition-colors cursor-pointer flex items-center space-x-2">
              <Upload className="w-5 h-5" />
              <span>{uploading ? 'Uploading...' : 'Upload CSV'}</span>
              <input
                type="file"
                accept=".csv"
                onChange={handleFileUpload}
                disabled={uploading}
                className="hidden"
              />
            </label>
          </div>
        </div>

        {error && (
          <div className="bg-red-500 bg-opacity-10 border border-red-500 text-red-400 px-4 py-3 rounded-lg mb-6">
            {error}
          </div>
        )}

        {loading ? (
          <div className="flex items-center justify-center h-96">
            <div className="text-white text-xl">Loading logs...</div>
          </div>
        ) : (
          <>
            <div className="card overflow-x-auto">
              <table className="w-full">
                <thead>
                  <tr className="border-b border-gray-700 bg-gray-700">
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Source IP</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Destination IP</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Port</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Protocol</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Packet Size</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Duration</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Threat</th>
                    <th className="text-left text-gray-300 px-4 py-3 font-semibold">Time</th>
                  </tr>
                </thead>
                <tbody>
                  {logs.length > 0 ? (
                    logs.map((log) => (
                      <tr key={log.id} className="border-b border-gray-700 hover:bg-gray-700 transition-colors">
                        <td className="text-white px-4 py-3 font-mono text-sm">{log.source_ip}</td>
                        <td className="text-white px-4 py-3 font-mono text-sm">{log.destination_ip}</td>
                        <td className="text-white px-4 py-3 text-sm">{log.destination_port}</td>
                        <td className="text-white px-4 py-3 text-sm uppercase">{log.protocol}</td>
                        <td className="text-white px-4 py-3 text-sm">{log.packet_size} B</td>
                        <td className="text-white px-4 py-3 text-sm">{log.connection_duration.toFixed(2)} s</td>
                        <td className="px-4 py-3">
                          <span className={`px-2 py-1 rounded text-xs font-medium ${
                            log.threat_detected
                              ? 'bg-red-500 bg-opacity-20 text-red-400'
                              : 'bg-green-500 bg-opacity-20 text-green-400'
                          }`}>
                            {log.threat_detected ? 'Yes' : 'No'}
                          </span>
                        </td>
                        <td className="text-gray-400 px-4 py-3 text-sm">
                          {new Date(log.created_at).toLocaleTimeString()}
                        </td>
                      </tr>
                    ))
                  ) : (
                    <tr>
                      <td colSpan="8" className="text-gray-400 text-center py-8">
                        No logs found. Upload a CSV file to get started.
                      </td>
                    </tr>
                  )}
                </tbody>
              </table>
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
                disabled={logs.length < 10}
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
