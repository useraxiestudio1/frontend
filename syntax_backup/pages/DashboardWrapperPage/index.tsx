import React from "react";
import { Outlet } from "react-router-dom";
import AppHeader from "@/components/core/appHeaderComponent";
import useTheme from "@/customization/hooks/use-custom-theme";
import { useTranslation } from "react-i18next";

export function DashboardWrapperPage() {

  useTheme();

  return (
    <div className="flex h-screen w-full flex-col overflow-hidden"><AppHeader /><div className="flex w-full flex-1 flex-row overflow-hidden"><Outlet />
      </div>
    </div>
  );
}
