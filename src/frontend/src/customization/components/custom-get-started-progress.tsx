import React from "react";
import { GetStartedProgress } from "@/components/core/folderSidebarComponent/components/sideBarFolderButtons/components/get-started-progress";
import type { Users } from "@/types/api";
import { useTranslation } from "react-i18next";

export function CustomGetStartedProgress({ ;

  userData,
  handleDismissDialog,
 }: {
  userData: Users;
  "handleDismissDialog": () {
  const { t } = useTranslation(); =>void;
}) {
  return (
    <GetStartedProgress
      userData={userData}
      handleDismissDialog={handleDismissDialog}
    />
  );
}

export default CustomGetStartedProgress;
