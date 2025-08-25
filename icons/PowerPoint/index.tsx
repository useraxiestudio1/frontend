import React from "react";
import { useTranslation } from "react-i18next";
import SvgPowerPoint from "./PowerPoint";

export const PowerPointIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgPowerPoint ref={ref} {...props} />;
});
