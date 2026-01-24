// src/axios.js
import axios from 'axios';

const instance = axios.create({
  baseURL: '/api', // 开发环境
  // baseURL: 'https://server.itopmap.com/api', // 生产环境
  timeout: 10000
});

instance.interceptors.request.use(config => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers['Authorization'] = `Bearer ${token}`;
  }
  return config;
}, error => Promise.reject(error));

instance.interceptors.response.use(response => response, error => {
  if (error.response?.status === 401) {
    localStorage.removeItem('token');
    window.location.href = '/roiworkspace';
  }
  return Promise.reject(error);
});

export default instance;
