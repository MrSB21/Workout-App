import { SidebarProvider, SidebarTrigger } from '@/components/ui/sidebar';
import { Outlet, useNavigate } from 'react-router-dom';
import { DashboardSidebar } from '@/components/dashboard-sidebar';
import { axiosClient } from '@/axiosClient';
import { useQuery } from '@tanstack/react-query';
import { useEffect } from 'react';

function DashboardLayout() {
  const client = axiosClient('USER');
  const navigate = useNavigate();

  const fetchUserDetails = async () => {
    const token = localStorage.getItem('access_token');
    if (token) {
      client.defaults.headers.common['Authorization'] = `Bearer ${token}`;
    }
    try {
      const response = await client.get('users/details');
      return response.data;
    } catch (error: any) {
      if (error.response?.status === 401 || error.response?.status === 403) {
        localStorage.removeItem('access_token');
        localStorage.removeItem('refresh_token');
        navigate('/auth/login');
      }
      throw error; // Re-throw the error for react-query to handle
    }
  };

  const { data: userDetails, refetch } = useQuery({
    queryKey: ['userDetails'],
    queryFn: fetchUserDetails,
    enabled: false,
  });

  useEffect(() => {
    if (!userDetails) {
      refetch();
    }
  }, [userDetails, refetch]);

  return (
    <SidebarProvider>
      <DashboardSidebar />
      <main className="flex-1 p-10 overflow-y-auto bg-background">
        <Outlet />
      </main>
    </SidebarProvider>
  );
}

export { DashboardLayout };
