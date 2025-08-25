import React from "react";
import { useTranslation } from "react-i18next";
import SvgZepMemory from "./ZepMemory";

export const ZepMemoryIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgZepMemory ref={ref} {...props} />;
});
