import axios from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface HealthData {
  status: string;
  qdrant_connected: boolean;
  ollama_connected: boolean;
  models_available?: Record<string, boolean>;
}

export interface SourceDocument {
  source: string;
  page: number;
  content: string;
}

export interface ChatResponse {
  answer: string;
  source_documents: SourceDocument[];
}

export interface UploadResponse {
  message: string;
  filename: string;
  chunks_created: number;
}

// Health check
export async function checkHealth(): Promise<{ healthy: boolean; data: HealthData | null }> {
  try {
    const response = await axios.get<HealthData>(`${API_URL}/health`, { timeout: 5000 });
    return {
      healthy: response.data.status === 'healthy',
      data: response.data,
    };
  } catch (error) {
    console.error('Health check failed:', error);
    return { healthy: false, data: null };
  }
}

// Upload document
export async function uploadDocument(file: File): Promise<{ success: boolean; data?: UploadResponse; error?: string }> {
  try {
    const formData = new FormData();
    formData.append('file', file);

    const response = await axios.post<UploadResponse>(`${API_URL}/upload-doc`, formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
      timeout: 300000, // 5 minutes
    });

    return { success: true, data: response.data };
  } catch (error: any) {
    console.error('Upload failed:', error);
    return {
      success: false,
      error: error.response?.data?.detail || error.message || 'Upload failed',
    };
  }
}

// Ask question
export async function askQuestion(question: string): Promise<{ success: boolean; data?: ChatResponse; error?: string }> {
  try {
    const response = await axios.post<ChatResponse>(
      `${API_URL}/chat`,
      { question },
      { timeout: 120000 } // 2 minutes
    );

    return { success: true, data: response.data };
  } catch (error: any) {
    console.error('Chat failed:', error);
    return {
      success: false,
      error: error.response?.data?.detail || error.message || 'Query failed',
    };
  }
}

// Clear all documents
export async function clearDocuments(): Promise<{ success: boolean; error?: string }> {
  try {
    await axios.delete(`${API_URL}/clear-documents`, { timeout: 10000 });
    return { success: true };
  } catch (error: any) {
    console.error('Clear documents failed:', error);
    return {
      success: false,
      error: error.response?.data?.detail || error.message || 'Clear failed',
    };
  }
}
