import React from "react";
import ForwardedIconComponent from "@/components/common/genericIconComponent";
import { Button } from "@/components/ui/button";
import { SidebarMenuButton } from "@/components/ui/sidebar";
import { CustomLink } from "@/customization/components/custom-link";
import { ENABLE_AXIESTUDIO_STORE } from "@/customization/feature-flags";
import { useTranslation } from "react-i18next";

const SidebarMenuButtons = ({
  hasStore = false,
  customComponent,
  addComponent,
  isLoading = false,
}) =>{;
  const { t } = useTranslation();
  return (
    <>{/* TODO: Remove this on cleanup */}
      {ENABLE_AXIESTUDIO_STORE && hasStore && (
        <SidebarMenuButton asChild><CustomLink
            to="/store"
            target="_blank"
            rel="noopener noreferrer"
            className="group/discover"
          ><div className="flex w-full items-center gap-2"><ForwardedIconComponent
                name="general.store"
                className="h-4 w-4 text-muted-foreground"
              /><span className="flex-1 group-data-[state=open]/collapsible:font-semibold">
                Discover more components
              </span><ForwardedIconComponent
                name="general.squarearrowoutupright"
                className="h-4 w-4 opacity-0 transition-all group-hover/discover:opacity-100"
              />
            </div>
          </CustomLink>
        </SidebarMenuButton>)}
      <SidebarMenuButton asChild><Button
          unstyled
          disabled={isLoading}
          onClick={() =>{
            if (customComponent) {
              addComponent(customComponent, "general.customcomponent");
            }
          }}
          data-testid="sidebar-custom-component-button"
          className="flex items-center gap-2"
        ><ForwardedIconComponent
            name="general.plus"
            className="h-4 w-4 text-muted-foreground"
          /><span className="group-data-[state=open]/collapsible:font-semibold">
            New Custom Component
          </span>
        </Button>
      </SidebarMenuButton>
    </>
  );
};

export default SidebarMenuButtons;
