'use client';

import { FileText, ChevronDown } from 'lucide-react';
import { useState } from 'react';
import { SourceDocument } from '@/lib/api';

interface SourceCardProps {
  sources: SourceDocument[];
}

export default function SourceCard({ sources }: SourceCardProps) {
  const [expanded, setExpanded] = useState(false);

  if (!sources || sources.length === 0) return null;

  return (
    <div className="mt-3 animate-slide-up">
      <button
        onClick={() => setExpanded(!expanded)}
        className="flex items-center gap-2 text-sm font-medium text-amber-600 hover:text-amber-700 transition-colors"
      >
        <FileText className="h-4 w-4" />
        <span>View {sources.length} Source{sources.length > 1 ? 's' : ''}</span>
        <ChevronDown
          className={`h-4 w-4 transition-transform ${expanded ? 'rotate-180' : ''}`}
        />
      </button>

      {expanded && (
        <div className="mt-3 space-y-2 animate-slide-up">
          {sources.map((source, idx) => (
            <div
              key={idx}
              className="bg-gradient-to-r from-amber-50 to-orange-50 border border-amber-200 rounded-lg p-4"
            >
              <div className="flex items-start gap-3">
                <div className="flex-shrink-0 w-8 h-8 bg-amber-500 rounded-full flex items-center justify-center text-white font-bold text-sm">
                  {idx + 1}
                </div>
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 mb-2">
                    <FileText className="h-4 w-4 text-amber-600" />
                    <span className="text-sm font-semibold text-amber-900">
                      {source.source}
                    </span>
                    <span className="text-xs text-amber-600 bg-amber-100 px-2 py-0.5 rounded-full">
                      Page {source.page}
                    </span>
                  </div>
                  <p className="text-sm text-gray-700 leading-relaxed italic">
                    "{source.content}"
                  </p>
                </div>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
