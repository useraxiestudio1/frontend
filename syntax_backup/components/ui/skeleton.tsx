import React from "react";
import { cn } from "../../utils/utils";
import { useTranslation } from "react-i18next";

function Skeleton({ className,
  ...props
 }: React.HTMLAttributes<HTMLDivElement>) {
  
  return (
    <div
      className={cn("animate-pulse rounded-md bg-border", className)}
      {...props}
    />
  );
}

export { Skeleton };
