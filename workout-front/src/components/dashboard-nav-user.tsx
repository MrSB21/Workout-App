import { Avatar, AvatarFallback } from "@radix-ui/react-avatar"
import { SidebarMenu, SidebarMenuItem } from "@/components/ui/sidebar"
import { LogOut } from "lucide-react"
import { Button } from "./ui/button"

function DashboardNavUser(){
    return(
        <div className="">
            <SidebarMenu>
                <SidebarMenuItem className="flex items-center gap-3">
                <Avatar className="h-8 w-8 rounded-lg grayscale">
                    {/* if we had user image we can use avatar */}
                    {/* <AvatarImage src={user.avatar} alt={user.name} /> */}
                    <AvatarFallback className="rounded-lg">UN</AvatarFallback>
                </Avatar>
                <div className="grid flex-1 text-left text-sm leading-tight">
                    <span className="truncate font-medium">{`username`}</span>
                    <span className="truncate text-xs text-muted-foreground">
                    {'email@mail.com'}
                    </span>
                </div>
                <Button
              size="icon"
              className="h-9 w-9 shrink-0 group-data-[collapsible=icon]:opacity-0"
              variant="outline"
            >
              <LogOut />
              <span className="sr-only">Inbox</span>
            </Button>
                </SidebarMenuItem>
            </SidebarMenu>
        </div>
    )
}

export {DashboardNavUser}