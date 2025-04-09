import { SidebarProvider, SidebarTrigger } from '@/components/ui/sidebar';
import { Outlet } from 'react-router-dom';
import { DashboardSidebar } from '@/components/dashboard-sidebar';

function DashboardLayout() {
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

// <div>
//             <main><Outlet /></main>
//         </div>
