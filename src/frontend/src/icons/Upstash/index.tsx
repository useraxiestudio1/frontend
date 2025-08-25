import React from "react";
import { useTranslation } from "react-i18next";
import UpstashIcon from "./UpstashIcon";

export const UpstashSvgIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <UpstashIcon ref={ref} {...props} />;
});
