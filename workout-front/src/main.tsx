import { Children, StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import './index.css';
import { createBrowserRouter, RouterProvider } from 'react-router-dom';
import Login from './pages/auth/login.jsx';
import { RegisterPage } from './pages/auth/register.js';
import App from './App';
import { ThemeProvider } from './components/theme-provider';

const router = createBrowserRouter([
  {
    path: '/auth/login',
    element: <Login />,
  },
  {
    path: 'auth/register',
    element: <RegisterPage />,
  },
]);

createRoot(document.getElementById('root')).render(
  <ThemeProvider storageKey="vite-ui-theme">
    <StrictMode>
      <RouterProvider router={router} />
    </StrictMode>
  </ThemeProvider>
);
