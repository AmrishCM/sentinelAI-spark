// Navbar component
import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { Shield, LogOut, Menu } from 'lucide-react';

export default function Navbar({ user, onLogout }) {
  const navigate = useNavigate();
  const [menuOpen, setMenuOpen] = React.useState(false);

  const handleLogout = () => {
    onLogout();
    navigate('/login');
  };

  return (
    <nav className="bg-gray-800 border-b border-gray-700">
      <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
        {/* Logo */}
        <Link to="/dashboard" className="flex items-center space-x-2 hover:opacity-80 transition-opacity">
          <Shield className="w-8 h-8 text-blue-500" />
          <span className="text-2xl font-bold text-white">SentinelAI</span>
        </Link>

        {/* Desktop Navigation */}
        <div className="hidden md:flex items-center space-x-6">
          <Link to="/dashboard" className="text-gray-300 hover:text-white transition-colors">
            Dashboard
          </Link>
          <Link to="/threats" className="text-gray-300 hover:text-white transition-colors">
            Threats
          </Link>
          <Link to="/alerts" className="text-gray-300 hover:text-white transition-colors">
            Alerts
          </Link>
          <Link to="/logs" className="text-gray-300 hover:text-white transition-colors">
            Logs
          </Link>
        </div>

        {/* User Menu */}
        <div className="flex items-center space-x-4">
          <span className="hidden md:block text-gray-400 text-sm">
            {user?.username || 'User'}
          </span>
          <button
            onClick={handleLogout}
            className="flex items-center space-x-2 text-red-400 hover:text-red-300 transition-colors"
          >
            <LogOut className="w-5 h-5" />
            <span className="hidden md:inline">Logout</span>
          </button>

          {/* Mobile Menu Button */}
          <button
            onClick={() => setMenuOpen(!menuOpen)}
            className="md:hidden text-gray-300"
          >
            <Menu className="w-6 h-6" />
          </button>
        </div>
      </div>

      {/* Mobile Navigation */}
      {menuOpen && (
        <div className="md:hidden border-t border-gray-700">
          <Link to="/dashboard" className="block px-4 py-2 text-gray-300 hover:bg-gray-700">
            Dashboard
          </Link>
          <Link to="/threats" className="block px-4 py-2 text-gray-300 hover:bg-gray-700">
            Threats
          </Link>
          <Link to="/alerts" className="block px-4 py-2 text-gray-300 hover:bg-gray-700">
            Alerts
          </Link>
          <Link to="/logs" className="block px-4 py-2 text-gray-300 hover:bg-gray-700">
            Logs
          </Link>
        </div>
      )}
    </nav>
  );
}
