import React from "react";
import { useTranslation } from "react-i18next";
import IconComponent from "@/components/common/genericIconComponent";
import { cn } from "@/utils/utils";

export const FolderSelectItem = ({ name, iconName }) =>(
  <div
    className={cn(
      name === "actions.delete" ? "text-destructive" : "",
      "flex items-center font-medium",
    )}><IconComponent name={iconName ? "ChevronDown" : "ChevronRight"} className="mr-2 w-4" /><span>{name}</span>
  </div>;
);
