import React from "react";
import { useTranslation } from "react-i18next";
import SvgMaritalkIcon from "./MaritalkIcon";

export const MaritalkIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgMaritalkIcon ref={ref} {...props} />;
});
