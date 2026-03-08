'use client';

import { useState } from 'react';
import { Brain, FileText, MessageSquare, Zap, Shield, Database, Trash2, FolderX } from 'lucide-react';
import ChatInterface from '@/components/ChatInterface';
import DocumentUpload from '@/components/DocumentUpload';
import StatusIndicator from '@/components/StatusIndicator';
import { clearDocuments } from '@/lib/api';

export default function Home() {
  const [uploadedFiles, setUploadedFiles] = useState<Array<{ name: string; chunks: number }>>([]);
  const [stats, setStats] = useState({ documents: 0, queries: 0, chunks: 0 });
  const [clearing, setClearing] = useState(false);

  const handleUploadSuccess = (filename: string, chunks: number) => {
    setUploadedFiles((prev) => [...prev, { name: filename, chunks }]);
    setStats((prev) => ({
      ...prev,
      documents: prev.documents + 1,
      chunks: prev.chunks + chunks,
    }));
  };

  const clearChat = () => {
    if (confirm('Clear all chat history?')) {
      window.location.reload();
    }
  };

  const handleClearAllDocuments = async () => {
    if (!confirm('⚠️ This will delete ALL uploaded documents and chat history. Continue?')) {
      return;
    }

    setClearing(true);
    const result = await clearDocuments();
    
    if (result.success) {
      setUploadedFiles([]);
      setStats({ documents: 0, queries: 0, chunks: 0 });
      alert('✅ All documents cleared successfully!');
      window.location.reload();
    } else {
      alert(`❌ Failed to clear documents: ${result.error}`);
    }
    
    setClearing(false);
  };

  return (
    <div className="min-h-screen flex">
      {/* Sidebar */}
      <aside className="w-80 bg-gradient-to-b from-primary-900 to-primary-800 text-white p-6 shadow-xl flex flex-col">
        {/* Logo */}
        <div className="text-center pb-6 border-b border-primary-700 mb-6">
          <div className="flex items-center justify-center gap-3 mb-2">
            <Brain className="h-10 w-10" />
            <h1 className="text-3xl font-bold">Docu-Brain</h1>
          </div>
          <p className="text-sm text-primary-200">AI Document Intelligence</p>
        </div>

        {/* Status */}
        <div className="mb-6">
          <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
            <Database className="h-4 w-4" />
            System Status
          </h3>
          <StatusIndicator />
        </div>

        {/* Upload Section */}
        <div className="mb-6">
          <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
            <FileText className="h-4 w-4" />
            Upload Documents
          </h3>
          <DocumentUpload onUploadSuccess={handleUploadSuccess} />
        </div>

        {/* Document Library */}
        {uploadedFiles.length > 0 && (
          <div className="mb-6 flex-1 overflow-y-auto">
            <h3 className="text-sm font-semibold mb-3 flex items-center gap-2">
              <FileText className="h-4 w-4" />
              Document Library ({uploadedFiles.length})
            </h3>
            <div className="space-y-2">
              {uploadedFiles.map((file, idx) => (
                <div
                  key={idx}
                  className="bg-primary-800 bg-opacity-50 rounded-lg p-3 border border-primary-700"
                >
                  <div className="flex items-start gap-2">
                    <FileText className="h-4 w-4 flex-shrink-0 mt-0.5" />
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium truncate">{file.name}</p>
                      <p className="text-xs text-primary-300">
                        {file.chunks} chunks • Document #{idx + 1}
                      </p>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Stats */}
        {stats.documents > 0 && (
          <div className="mb-6">
            <h3 className="text-sm font-semibold mb-3">Session Stats</h3>
            <div className="grid grid-cols-2 gap-2">
              <div className="bg-primary-800 bg-opacity-50 rounded-lg p-3 text-center border border-primary-700">
                <div className="text-2xl font-bold">{stats.documents}</div>
                <div className="text-xs text-primary-300">Documents</div>
              </div>
              <div className="bg-primary-800 bg-opacity-50 rounded-lg p-3 text-center border border-primary-700">
                <div className="text-2xl font-bold">{stats.chunks}</div>
                <div className="text-xs text-primary-300">Chunks</div>
              </div>
            </div>
          </div>
        )}

        {/* Actions */}
        <div className="space-y-2 mt-auto pt-4 border-t border-primary-700">
          <button
            onClick={clearChat}
            className="w-full flex items-center justify-center gap-2 py-2 px-4 bg-primary-800 hover:bg-primary-700 rounded-lg transition-colors text-sm"
          >
            <Trash2 className="h-4 w-4" />
            Clear Chat
          </button>
          {uploadedFiles.length > 0 && (
            <button
              onClick={handleClearAllDocuments}
              disabled={clearing}
              className="w-full flex items-center justify-center gap-2 py-2 px-4 bg-red-600 hover:bg-red-700 rounded-lg transition-colors text-sm disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <FolderX className="h-4 w-4" />
              {clearing ? 'Clearing...' : 'Clear All Documents'}
            </button>
          )}
        </div>

        {/* Features */}
        <div className="mt-6 pt-6 border-t border-primary-700 space-y-2 text-xs">
          <div className="flex items-center gap-2 text-primary-200">
            <Shield className="h-3 w-3" />
            <span>100% Private & Local</span>
          </div>
          <div className="flex items-center gap-2 text-primary-200">
            <Zap className="h-3 w-3" />
            <span>GPU Accelerated</span>
          </div>
          <div className="flex items-center gap-2 text-primary-200">
            <MessageSquare className="h-3 w-3" />
            <span>Powered by Llama3</span>
          </div>
        </div>
      </aside>

      {/* Main Content */}
      <main className="flex-1 flex flex-col">
        {/* Header */}
        <header className="bg-white border-b border-gray-200 shadow-sm">
          <div className="max-w-7xl mx-auto px-6 py-4">
            <div className="flex items-center justify-between">
              <div>
                <h2 className="text-2xl font-bold bg-gradient-to-r from-primary-600 to-secondary-600 bg-clip-text text-transparent">
                  Document Intelligence Chat
                </h2>
                <p className="text-sm text-gray-600 mt-1">
                  Ask anything about your documents. Get instant, AI-powered answers.
                </p>
              </div>
              {uploadedFiles.length > 0 && (
                <div className="flex items-center gap-6">
                  <div className="text-center">
                    <div className="text-2xl font-bold text-primary-600">{uploadedFiles.length}</div>
                    <div className="text-xs text-gray-500">Documents</div>
                  </div>
                  <div className="text-center">
                    <div className="text-2xl font-bold text-secondary-600">{stats.queries}</div>
                    <div className="text-xs text-gray-500">Queries</div>
                  </div>
                </div>
              )}
            </div>
          </div>
        </header>

        {/* Chat Area */}
        <div className="flex-1 overflow-hidden">
          <ChatInterface hasDocuments={uploadedFiles.length > 0} />
        </div>

        {/* Footer */}
        <footer className="bg-white border-t border-gray-200 py-4">
          <div className="max-w-7xl mx-auto px-6">
            <div className="flex items-center justify-between text-sm text-gray-600">
              <div className="flex items-center gap-2">
                <Brain className="h-4 w-4 text-primary-600" />
                <span className="font-semibold">Docu-Brain v1.0.0</span>
              </div>
              <div className="flex items-center gap-4 text-xs">
                <span>⚡ GPU Accelerated</span>
                <span>🔒 100% Local & Secure</span>
                <span>🤖 Powered by Llama3</span>
              </div>
            </div>
          </div>
        </footer>
      </main>
    </div>
  );
}
