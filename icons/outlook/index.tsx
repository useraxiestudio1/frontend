import React from "react";
import { useTranslation } from "react-i18next";
import OutlookIconSVG from "./outlook";

export const OutlookIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <OutlookIconSVG ref={ref} {...props} />;
});
