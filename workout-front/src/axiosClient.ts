import axios from 'axios';

export const SERVICES = {
  AUTH: 'http://localhost:10000/',
  USER:'',
  WORKOUT: '',
  PROGRESS: ''
}as const

function axiosClient(service: keyof typeof SERVICES ){
  const client = axios.create({
    baseURL: SERVICES[service],
    headers: {
      'Content-Type': 'application/json',
    },
  });

  return client
}




export { axiosClient };
