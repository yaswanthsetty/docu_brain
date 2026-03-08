'use client';

import { useEffect, useState } from 'react';
import { CheckCircle2, XCircle, Loader2 } from 'lucide-react';
import { checkHealth, HealthData } from '@/lib/api';

export default function StatusIndicator() {
  const [health, setHealth] = useState<{ healthy: boolean; data: HealthData | null } | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const checkStatus = async () => {
      const result = await checkHealth();
      setHealth(result);
      setLoading(false);
    };

    checkStatus();
    const interval = setInterval(checkStatus, 10000); // Check every 10s

    return () => clearInterval(interval);
  }, []);

  if (loading) {
    return (
      <div className="flex items-center gap-2 text-gray-500 text-sm">
        <Loader2 className="h-4 w-4 animate-spin" />
        <span>Checking status...</span>
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {health?.healthy ? (
        <div className="bg-gradient-to-r from-green-50 to-emerald-50 border border-green-200 rounded-lg p-4">
          <div className="flex items-center gap-2 mb-2">
            <CheckCircle2 className="h-5 w-5 text-green-600" />
            <h3 className="font-semibold text-green-900">All Systems Operational</h3>
          </div>
          <p className="text-sm text-green-700">Ready to process your documents</p>

          {health.data && (
            <div className="mt-3 pt-3 border-t border-green-200">
              <div className="grid grid-cols-2 gap-2 text-xs">
                <div className="flex items-center gap-1">
                  <div className={`w-2 h-2 rounded-full ${health.data.qdrant_connected ? 'bg-green-500' : 'bg-red-500'}`} />
                  <span className="text-green-700">Qdrant</span>
                </div>
                <div className="flex items-center gap-1">
                  <div className={`w-2 h-2 rounded-full ${health.data.ollama_connected ? 'bg-green-500' : 'bg-red-500'}`} />
                  <span className="text-green-700">Ollama</span>
                </div>
              </div>
            </div>
          )}
        </div>
      ) : (
        <div className="bg-gradient-to-r from-red-50 to-rose-50 border border-red-200 rounded-lg p-4">
          <div className="flex items-center gap-2 mb-2">
            <XCircle className="h-5 w-5 text-red-600" />
            <h3 className="font-semibold text-red-900">System Offline</h3>
          </div>
          <p className="text-sm text-red-700 mb-2">Please start Docker services</p>
          <code className="text-xs bg-red-100 text-red-800 px-2 py-1 rounded">
            docker-compose up -d
          </code>
        </div>
      )}
    </div>
  );
}
