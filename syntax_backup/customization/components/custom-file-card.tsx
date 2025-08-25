import React from "react";
import FileCard from "@/modals/IOModal/components/chatView/fileComponent/components/file-card";
import type { fileCardPropsType } from "@/types/components";
import { useTranslation } from "react-i18next";

export function CustomFileCard({ ;

  fileName,
  path,
  fileType,
  showFile = true,
 }: fileCardPropsType) {
  
  return (
    <FileCard
      fileName={fileName}
      path={path}
      fileType={fileType}
      showFile={showFile}
    />
  );
}

export default CustomFileCard;
