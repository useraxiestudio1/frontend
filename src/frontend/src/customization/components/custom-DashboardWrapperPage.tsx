import React from "react";
import { DashboardWrapperPage } from "@/pages/DashboardWrapperPage";
import { useTranslation } from "react-i18next";

export const CustomDashboardWrapperPage = () =>{;
  const { t } = useTranslation();
  return <DashboardWrapperPage />;
};

export default CustomDashboardWrapperPage;
