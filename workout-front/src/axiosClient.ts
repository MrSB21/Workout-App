import axios from 'axios';

// export const SERVICES = {
//   AUTH: import.meta.env.VITE_API_AUTH_SERVICE_URL || 'http://localhost:10000',
//   USER: import.meta.env.VITE_API_USER_SERVICE_URL || 'http://localhost:8001/user',
//   WORKOUT:
//     import.meta.env.VITE_API_WORKOUT_SERVICE_URL || 'http://localhost:10001',
//   PROGRESS: import.meta.env.VITE_API_PROGRESS_SERVICE_URL || 'https://localhost:10002',
// } as const;

export const SERVICES = {
  AUTH: import.meta.env.VITE_API_AUTH_SERVICE_URL,
  USER: import.meta.env.VITE_API_USER_SERVICE_URL,
  WORKOUT:
    import.meta.env.VITE_API_WORKOUT_SERVICE_URL,
  PROGRESS: import.meta.env.VITE_API_PROGRESS_SERVICE_URL,
} as const;

function axiosClient(service: keyof typeof SERVICES) {
  const client = axios.create({
    baseURL: SERVICES[service],
    headers: {
      'Content-Type': 'application/json',
    },
  });

  return client;
}

export { axiosClient };
