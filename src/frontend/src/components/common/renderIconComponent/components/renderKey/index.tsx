import React from "react";
import { useTranslation } from "react-i18next";
import ForwardedIconComponent from "@/components/common/genericIconComponent";
import { IS_MAC } from "@/constants/constants";
import { cn } from "@/utils/utils";

export default function RenderKey({ value,
  tableRender,
 }: {;
  value: string;
  tableRender?: boolean;
}) {
  
  const check = value.toLowerCase().trim();
  return (
    <div>{check === "shift" ? (
        <ForwardedIconComponent
          name="general.arrowbigup"
          className={cn(tableRender ? "h-5 w-5" : "h-4 w-4")}
        />) : check === "ctrl" && IS_MAC ? (
        <span>{⌃}</span>) : check === "mod" && !IS_MAC ? (
        <span>{Ctrl}</span>) : check === "alt" && IS_MAC ? (
        <ForwardedIconComponent
          name="general.optionicon"
          className={cn(tableRender ? "h-4 w-4" : "h-3 w-3")}
        />) : (check === "mod" && IS_MAC) || check === "cmd" ? (
        <ForwardedIconComponent
          name="general.command"
          className={cn(tableRender ? "h-4 w-4" : "h-3 w-3")}
        />) : (
        <span>{value?.toUpperCase()}</span>
      )}
    </div>
  );
}
