import React from "react";
import { Outlet } from "react-router-dom";
import { useCustomPostAuth } from "@/customization/hooks/use-custom-post-auth";
import { useTranslation } from "react-i18next";

export function AppAuthenticatedPage() {

  useCustomPostAuth();

  return <Outlet />;
}
