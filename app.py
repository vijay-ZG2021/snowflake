import React, { useState } from 'react';
import { Database, CheckCircle, XCircle, Loader, Table, BarChart3, Settings } from 'lucide-react';

export default function SnowflakeDashboard() {
  const [connectionConfig, setConnectionConfig] = useState({
    account: '',
    username: '',
    password: '',
    warehouse: '',
    database: '',
    schema: ''
  });
  
  const [isConnected, setIsConnected] = useState(false);
  const [isConnecting, setIsConnecting] = useState(false);
  const [connectionError, setConnectionError] = useState('');
  const [sampleData, setSampleData] = useState(null);
  const [activeTab, setActiveTab] = useState('connection');

  const handleInputChange = (e) => {
    setConnectionConfig({
      ...connectionConfig,
      [e.target.name]: e.target.value
    });
  };

  const handleConnect = async () => {
    setIsConnecting(true);
    setConnectionError('');
    
    // Simulate connection attempt
    setTimeout(() => {
      if (connectionConfig.account && connectionConfig.username && connectionConfig.password) {
        setIsConnected(true);
        setIsConnecting(false);
        
        // Simulate sample data retrieval
        setSampleData({
          tables: ['CUSTOMERS', 'ORDERS', 'PRODUCTS', 'TRANSACTIONS'],
          rowCount: 1250000,
          lastSync: new Date().toLocaleString(),
          queryPerformance: '2.3s avg',
          storageUsed: '45.2 GB'
        });
        
        setActiveTab('dashboard');
      } else {
        setConnectionError('Please fill in all required fields');
        setIsConnecting(false);
      }
    }, 1500);
  };

  const handleDisconnect = () => {
    setIsConnected(false);
    setSampleData(null);
    setConnectionError('');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 p-6">
      <div className="max-w-6xl mx-auto">
        {/* Header */}
        <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <Database className="w-8 h-8 text-blue-600" />
              <h1 className="text-3xl font-bold text-gray-800">Snowflake Dashboard</h1>
            </div>
            <div className="flex items-center space-x-2">
              {isConnected ? (
                <>
                  <CheckCircle className="w-5 h-5 text-green-500" />
                  <span className="text-green-600 font-semibold">Connected</span>
                </>
              ) : (
                <>
                  <XCircle className="w-5 h-5 text-gray-400" />
                  <span className="text-gray-500">Not Connected</span>
                </>
              )}
            </div>
          </div>
        </div>

        {/* Navigation Tabs */}
        <div className="bg-white rounded-lg shadow-lg mb-6">
          <div className="flex border-b">
            <button
              onClick={() => setActiveTab('connection')}
              className={`flex items-center space-x-2 px-6 py-4 font-semibold transition-colors ${
                activeTab === 'connection'
                  ? 'border-b-2 border-blue-600 text-blue-600'
                  : 'text-gray-600 hover:text-gray-800'
              }`}
            >
              <Settings className="w-5 h-5" />
              <span>Connection</span>
            </button>
            <button
              onClick={() => setActiveTab('dashboard')}
              disabled={!isConnected}
              className={`flex items-center space-x-2 px-6 py-4 font-semibold transition-colors ${
                activeTab === 'dashboard'
                  ? 'border-b-2 border-blue-600 text-blue-600'
                  : 'text-gray-600 hover:text-gray-800'
              } ${!isConnected ? 'opacity-50 cursor-not-allowed' : ''}`}
            >
              <BarChart3 className="w-5 h-5" />
              <span>Dashboard</span>
            </button>
          </div>
        </div>

        {/* Connection Tab */}
        {activeTab === 'connection' && (
          <div className="bg-white rounded-lg shadow-lg p-8">
            <h2 className="text-2xl font-bold text-gray-800 mb-6">Connection Configuration</h2>
            
            <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Account Identifier *
                </label>
                <input
                  type="text"
                  name="account"
                  value={connectionConfig.account}
                  onChange={handleInputChange}
                  placeholder="xy12345.us-east-1"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  disabled={isConnected}
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Username *
                </label>
                <input
                  type="text"
                  name="username"
                  value={connectionConfig.username}
                  onChange={handleInputChange}
                  placeholder="your_username"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  disabled={isConnected}
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Password *
                </label>
                <input
                  type="password"
                  name="password"
                  value={connectionConfig.password}
                  onChange={handleInputChange}
                  placeholder="••••••••"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  disabled={isConnected}
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Warehouse
                </label>
                <input
                  type="text"
                  name="warehouse"
                  value={connectionConfig.warehouse}
                  onChange={handleInputChange}
                  placeholder="COMPUTE_WH"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  disabled={isConnected}
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Database
                </label>
                <input
                  type="text"
                  name="database"
                  value={connectionConfig.database}
                  onChange={handleInputChange}
                  placeholder="MY_DATABASE"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  disabled={isConnected}
                />
              </div>

              <div>
                <label className="block text-sm font-semibold text-gray-700 mb-2">
                  Schema
                </label>
                <input
                  type="text"
                  name="schema"
                  value={connectionConfig.schema}
                  onChange={handleInputChange}
                  placeholder="PUBLIC"
                  className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                  disabled={isConnected}
                />
              </div>
            </div>

            {connectionError && (
              <div className="mt-6 p-4 bg-red-50 border border-red-200 rounded-lg">
                <p className="text-red-700 font-semibold">{connectionError}</p>
              </div>
            )}

            <div className="mt-8 flex space-x-4">
              {!isConnected ? (
                <button
                  onClick={handleConnect}
                  disabled={isConnecting}
                  className="flex items-center space-x-2 bg-blue-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-blue-700 disabled:bg-gray-400 transition-colors"
                >
                  {isConnecting ? (
                    <>
                      <Loader className="w-5 h-5 animate-spin" />
                      <span>Connecting...</span>
                    </>
                  ) : (
                    <>
                      <Database className="w-5 h-5" />
                      <span>Connect to Snowflake</span>
                    </>
                  )}
                </button>
              ) : (
                <button
                  onClick={handleDisconnect}
                  className="flex items-center space-x-2 bg-red-600 text-white px-6 py-3 rounded-lg font-semibold hover:bg-red-700 transition-colors"
                >
                  <XCircle className="w-5 h-5" />
                  <span>Disconnect</span>
                </button>
              )}
            </div>
          </div>
        )}

        {/* Dashboard Tab */}
        {activeTab === 'dashboard' && isConnected && sampleData && (
          <div className="space-y-6">
            {/* Stats Grid */}
            <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
              <div className="bg-white rounded-lg shadow-lg p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 font-semibold">Total Tables</p>
                    <p className="text-3xl font-bold text-gray-800 mt-2">{sampleData.tables.length}</p>
                  </div>
                  <Table className="w-12 h-12 text-blue-600 opacity-80" />
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-lg p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 font-semibold">Total Rows</p>
                    <p className="text-3xl font-bold text-gray-800 mt-2">{sampleData.rowCount.toLocaleString()}</p>
                  </div>
                  <Database className="w-12 h-12 text-green-600 opacity-80" />
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-lg p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 font-semibold">Avg Query Time</p>
                    <p className="text-3xl font-bold text-gray-800 mt-2">{sampleData.queryPerformance}</p>
                  </div>
                  <BarChart3 className="w-12 h-12 text-purple-600 opacity-80" />
                </div>
              </div>

              <div className="bg-white rounded-lg shadow-lg p-6">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm text-gray-600 font-semibold">Storage Used</p>
                    <p className="text-3xl font-bold text-gray-800 mt-2">{sampleData.storageUsed}</p>
                  </div>
                  <Settings className="w-12 h-12 text-orange-600 opacity-80" />
                </div>
              </div>
            </div>

            {/* Tables List */}
            <div className="bg-white rounded-lg shadow-lg p-8">
              <h3 className="text-xl font-bold text-gray-800 mb-4">Available Tables</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                {sampleData.tables.map((table, index) => (
                  <div
                    key={index}
                    className="flex items-center space-x-3 p-4 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors"
                  >
                    <Table className="w-6 h-6 text-blue-600" />
                    <span className="font-semibold text-gray-700">{table}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Connection Info */}
            <div className="bg-white rounded-lg shadow-lg p-8">
              <h3 className="text-xl font-bold text-gray-800 mb-4">Connection Details</h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-sm text-gray-600 font-semibold">Account</p>
                  <p className="text-gray-800 mt-1">{connectionConfig.account}</p>
                </div>
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-sm text-gray-600 font-semibold">Username</p>
                  <p className="text-gray-800 mt-1">{connectionConfig.username}</p>
                </div>
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-sm text-gray-600 font-semibold">Database</p>
                  <p className="text-gray-800 mt-1">{connectionConfig.database || 'N/A'}</p>
                </div>
                <div className="p-4 bg-gray-50 rounded-lg">
                  <p className="text-sm text-gray-600 font-semibold">Last Sync</p>
                  <p className="text-gray-800 mt-1">{sampleData.lastSync}</p>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
