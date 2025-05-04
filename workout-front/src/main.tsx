import { StrictMode } from 'react';
import { createRoot } from 'react-dom/client';
import { createBrowserRouter, RouterProvider } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';

import App from './App';
import { LoginPage } from './pages/auth/login';
import { RegisterPage } from './pages/auth/register';
import { ThemeProvider } from './components/theme-provider';
import './index.css';
import { DashboardLayout } from './layouts/dashboard';
import { DashboardPage } from './pages/dashboard';
import ProfilePage from './pages/dashboard/profile';
import { NewWorkoutPage } from './pages/dashboard/new-workout';
import { WorkoutsPage } from './pages/dashboard/workouts';
import { WorkoutDetails } from './pages/dashboard/workout-details';
import ProgressPage from './pages/dashboard/progress';

// ✅ Create TanStack Query Client
const queryClient = new QueryClient();

// ✅ Define Routes
const router = createBrowserRouter([
  {
    path: '/',
    element: <App />,
  },
  {
    path: '/auth/login',
    element: <LoginPage />,
  },
  {
    path: '/auth/register',
    element: <RegisterPage />,
  },
  {
    path: '/dashboard',
    element: <DashboardLayout />,
    children: [
      {
        index: true,
        element: <DashboardPage />,
      },
      {
        path: 'profile',
        element: <ProfilePage />,
      },
      {
        path: 'new-workout',
        element: <NewWorkoutPage />,
      },
      {
        path: 'workouts',
        element: <WorkoutsPage />,
      },
      {
        path: 'workouts/:id',
        element: <WorkoutDetails />,
      },
      {
        path: 'progress',
        element: <ProgressPage />,
      },
    ],
  },
]);

// ✅ Render Application
createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <ThemeProvider storageKey="vite-ui-theme">
        <RouterProvider router={router} />
      </ThemeProvider>
      <ReactQueryDevtools initialIsOpen={false} />
    </QueryClientProvider>
  </StrictMode>
);
