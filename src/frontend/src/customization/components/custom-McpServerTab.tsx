import React from "react";
import McpServerTab from "@/pages/MainPage/pages/homePage/components/McpServerTab";
import { useTranslation } from "react-i18next";

export const CustomMcpServerTab = ({ folderName }: { folderName: string }) =>{
;
  return <McpServerTab folderName={folderName} />;
};

export default CustomMcpServerTab;
