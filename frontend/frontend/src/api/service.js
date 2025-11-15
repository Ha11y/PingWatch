// src/api/service.js
import axios from 'axios'

const api = axios.create({
  baseURL: 'http://127.0.0.1:5000/api/services',
})

export const getServices = () => api.get('/')
export const addService = (data) => api.post('/', data)
export const deleteService = (id) => api.delete(`/${id}`)
