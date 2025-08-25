import React from "react";
import FetchErrorComponent from "@/components/common/fetchErrorComponent";
import type { fetchErrorComponentType } from "@/types/components";
import { useTranslation } from "react-i18next";

export function CustomFetchErrorComponent({ ;

  message,
  description,
  openModal,
  setRetry,
  isLoadingHealth,
 }: fetchErrorComponentType) {
  
  return (
    <FetchErrorComponent
      message={message}
      description={description}
      openModal={openModal}
      setRetry={setRetry}
      isLoadingHealth={isLoadingHealth}
    />
  );
}

export default CustomFetchErrorComponent;
