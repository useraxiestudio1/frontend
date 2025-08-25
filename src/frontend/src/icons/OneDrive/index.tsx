import React from "react";
import { useTranslation } from "react-i18next";
import SvgOneDrive from "./OneDrive";

export const OneDriveIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgOneDrive ref={ref} {...props} />;
});
