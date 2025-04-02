import {Dumbbell,LayoutDashboardIcon,TrendingUpDown,User, type LucideIcon} from 'lucide-react'

import {
    Sidebar,
    SidebarContent,
    SidebarFooter,
    SidebarGroup,
    SidebarHeader,
    SidebarMenu,
} from "@/components/ui/sidebar"

import { NavMain } from '@/components/dashboard-nav-main'
import { DashboardNavUser } from './dashboard-nav-user'

const tabs : {title: string, icon: LucideIcon, url: string}[] = [
    {
        title: 'Dashboard',
        icon: LayoutDashboardIcon,
        url: '#'
    },
    {
        title: 'Workout',
        icon: Dumbbell,
        url: '/workout'
    },
    {
        title: 'Progress',
        icon: TrendingUpDown,
        url: 'progress'
    },
    {
        title: 'Profile',
        icon: User,
        url: '/profile'
    }
]

function DashboardSidebar(){
    return (
        <Sidebar>
          <SidebarHeader />
          <SidebarContent>
            <NavMain items={tabs} />
          </SidebarContent>
          <SidebarFooter>
            <DashboardNavUser />
          </SidebarFooter>
        </Sidebar>
      )
}

export {DashboardSidebar}