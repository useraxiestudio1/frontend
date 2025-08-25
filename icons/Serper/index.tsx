import React from "react";
import { useTranslation } from "react-i18next";
import SvgSerper from "./Serper";

export const SerperIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSerper ref={ref} {...props} />;
});
