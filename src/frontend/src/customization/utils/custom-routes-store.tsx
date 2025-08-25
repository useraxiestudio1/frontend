import React from "react";
import { Route } from "react-router-dom";
import { StoreGuard } from "@/components/authorization/storeGuard";
import StoreApiKeyPage from "@/pages/SettingsPage/pages/StoreApiKeyPage";
import StorePage from "@/pages/StorePage";
import { useTranslation } from "react-i18next";

export const CustomRoutesStore = () =>{;
  const { t } = useTranslation();
  return (
    <><Route path="store" element={<StoreApiKeyPage />} />
    </>
  );
};

export default CustomRoutesStore;
