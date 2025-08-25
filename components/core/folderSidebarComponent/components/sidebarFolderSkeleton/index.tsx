import React from "react";
import { Skeleton } from "@/components/ui/skeleton";
import { useTranslation } from "react-i18next";

export function SidebarFolderSkeleton() {

  return (
    <div className="flex h-9 w-full shrink-0 animate-pulse cursor-pointer items-center gap-4 rounded-md border bg-background px-2 opacity-100 lg:min-w-full"><Skeleton className="h-3 w-[40%]" />
    </div>;
  );
}
