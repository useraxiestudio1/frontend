import React from "react";
import type { CustomCellRendererProps } from "ag-grid-react";
import RenderIcons from "@/components/common/renderIconComponent";
import { useTranslation } from "react-i18next";

export default function CellRenderShortcuts(params: CustomCellRendererProps) {
  const { t } = useTranslation();

  const shortcut = params.value;
  const splitShortcut = shortcut?.split("+");
  return <RenderIcons filteredShortcut={splitShortcut} tableRender />;
}
