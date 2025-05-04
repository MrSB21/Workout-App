import {
  Dumbbell,
  LayoutDashboardIcon,
  TrendingUpDown,
  User,
  Sun,
  Moon,
  type LucideIcon,
} from 'lucide-react';

import { useNavigate } from 'react-router-dom';
import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuItem,
} from '@/components/ui/sidebar';

import { useQueryClient } from '@tanstack/react-query';

import { NavMain } from '@/components/dashboard-nav-main';
import { DashboardNavUser } from './dashboard-nav-user';
import { Button } from './ui/button';
import { useTheme } from './theme-provider';

const tabs: { title: string; icon: LucideIcon; url: string }[] = [
  {
    title: 'Dashboard',
    icon: LayoutDashboardIcon,
    url: '/dashboard',
  },
  {
    title: 'Workout',
    icon: Dumbbell,
    url: '/dashboard/workouts',
  },
  {
    title: 'Progress',
    icon: TrendingUpDown,
    url: '/dashboard/progress',
  },
  {
    title: 'Profile',
    icon: User,
    url: '/dashboard/profile',
  },
];

function DashboardSidebar() {
  const { theme, toggleTheme } = useTheme();
  const navigate = useNavigate();

  const queryClient = useQueryClient();
  const user = queryClient.getQueryData(['userDetails']);
  const handleLogOut = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    queryClient.removeQueries(['userDetails']);
    navigate('/auth/login');
  };

  const handleClickOnTab = (url: string) => {
    if (url === '#') return;
    navigate(url);
  };

  return (
    <Sidebar>
      <SidebarHeader>
        <SidebarMenu>
          <SidebarMenuItem className="flex items-center justify-between w-full">
            Workout APP
            <Button
              size="icon"
              className="h-9 w-9 shrink-0 group-data-[collapsible=icon]:opacity-0 cursor-pointer"
              variant="ghost"
              onClick={toggleTheme}
            >
              {theme === 'dark' ? <Sun /> : <Moon />}
              <span className="sr-only">swith theme</span>
            </Button>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <NavMain items={tabs} navigate={handleClickOnTab} />
      </SidebarContent>
      <SidebarFooter>
        <DashboardNavUser
          username={user?.username}
          email={user?.email}
          onLogout={handleLogOut}
        />
      </SidebarFooter>
    </Sidebar>
  );
}

export { DashboardSidebar };
