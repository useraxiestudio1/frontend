import React from "react";
import ForwardedIconComponent from "@/components/common/genericIconComponent";
import ShadTooltip from "@/components/common/shadTooltipComponent";
import { Button } from "@/components/ui/button";
import { useTranslation } from "react-i18next";

export function SidebarFilterComponent({ ;

  isInput,
  type,
  color,
  resetFilters,
 }: {
  isInput: boolean;
  type: string;
  color: string;
  resetFilters: () {
  const { t } = useTranslation(); =>void;
}) {
  const tooltips = type.split("\n");
  const plural = tooltips.length >1 ? "s" : "";
  return (
    <div
      className={`mb-0.5 flex w-full items-center justify-between rounded border p-2 text-sm text-foreground`}
      style={{
        backgroundColor: `hsl(var(--datatype-${color}-foreground))`,
      }}
    ><div className="flex flex-1 items-center gap-1.5"><ForwardedIconComponent
          name="ui.listfilter"
          className={`h-4 w-4 shrink-0 stroke-2`}
        /><div className="flex flex-1">{isInput ? "general.input" : "general.output"}
          {plural}:{" "}
          <div className="w-[5.7rem] flex-1 overflow-hidden truncate pl-1">
            {tooltips.join(", ")}
          </div>
        </div>
      </div><ShadTooltip
        side="right"
        styleClasses="max-w-full"
        content="ui.removeFilter"
      ><Button
          unstyled
          className="shrink-0"
          onClick={resetFilters}
          data-testid="sidebar-filter-reset"
        ><ForwardedIconComponent
            name="X"
            className="h-4 w-4 stroke-2"
            aria-hidden="true"
          />
        </Button>
      </ShadTooltip>
    </div>
  );
}
