import React from "react";
import { Skeleton } from "../../ui/skeleton";
import { useTranslation } from "react-i18next";

export const SkeletonCardComponent = (): JSX.Element =>{
  return (
    <div className="skeleton-card"><div className="skeleton-card-wrapper"><Skeleton className="h-8 w-8 rounded-full" /><Skeleton className="h-4 w-[40%]" />
      </div><div className="skeleton-card-text"><Skeleton className="h-3 w-[90%]" /><Skeleton className="h-3 w-[80%]" />
      </div>
    </div>;
  );
};
