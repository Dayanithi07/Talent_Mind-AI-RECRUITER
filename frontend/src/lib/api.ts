import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api/v1';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const jobsApi = {
  list: () => apiClient.get('/jobs').then(res => res.data),
  get: (id: number) => apiClient.get(`/jobs/${id}`).then(res => res.data),
  create: (data: { title: string; department?: string; description: string }) => 
    apiClient.post('/jobs', data).then(res => res.data),
  upload: (formData: FormData) => 
    apiClient.post('/jobs/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    }).then(res => res.data),
};

export const resumesApi = {
  upload: (files: File[]) => {
    const formData = new FormData();
    files.forEach(file => formData.append('files', file));
    return apiClient.post('/resumes/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    }).then(res => res.data);
  }
};

export const rankingApi = {
  get: (jobId: number) => apiClient.get(`/ranking/${jobId}`).then(res => res.data),
  generate: (jobId: number) => apiClient.post('/ranking', { job_id: jobId }).then(res => res.data),
};

export const candidatesApi = {
  list: () => apiClient.get('/candidates').then(res => res.data),
  get: (id: number) => apiClient.get(`/candidates/${id}`).then(res => res.data),
};

export const analyticsApi = {
  get: () => apiClient.get('/analytics').then(res => res.data),
};

export const searchApi = {
  query: (query: string, topK = 10) => 
    apiClient.post('/search', { query, top_k: topK }).then(res => res.data),
};

export const chatbotApi = {
  send: (message: string, candidateId?: number, jobId?: number, history: any[] = []) => 
    apiClient.post('/chatbot', { message, candidate_id: candidateId, job_id: jobId, chat_history: history }).then(res => res.data),
};
