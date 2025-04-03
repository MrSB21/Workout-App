import {
  Dumbbell,
  LayoutDashboardIcon,
  TrendingUpDown,
  User,
  Sun,
  Moon,
  type LucideIcon,
} from 'lucide-react';

import {
  Sidebar,
  SidebarContent,
  SidebarFooter,
  SidebarGroup,
  SidebarHeader,
  SidebarMenu,
  SidebarMenuItem,
} from '@/components/ui/sidebar';

import { NavMain } from '@/components/dashboard-nav-main';
import { DashboardNavUser } from './dashboard-nav-user';
import { Button } from './ui/button';
import { useTheme } from './theme-provider';

const tabs: { title: string; icon: LucideIcon; url: string }[] = [
  {
    title: 'Dashboard',
    icon: LayoutDashboardIcon,
    url: '#',
  },
  {
    title: 'Workout',
    icon: Dumbbell,
    url: '/workout',
  },
  {
    title: 'Progress',
    icon: TrendingUpDown,
    url: 'progress',
  },
  {
    title: 'Profile',
    icon: User,
    url: '/profile',
  },
];

function DashboardSidebar() {
  const {theme, toggleTheme} = useTheme()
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
              {
                theme === 'dark' ? (<Sun/>) : (<Moon/>)
              }
              <span className="sr-only">swith theme</span>
            </Button>
          </SidebarMenuItem>
        </SidebarMenu>
      </SidebarHeader>
      <SidebarContent>
        <NavMain items={tabs} />
      </SidebarContent>
      <SidebarFooter>
        <DashboardNavUser />
      </SidebarFooter>
    </Sidebar>
  );
}

export { DashboardSidebar };
