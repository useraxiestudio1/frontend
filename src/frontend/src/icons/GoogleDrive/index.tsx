import React from "react";
import { useTranslation } from "react-i18next";
import SvgGoogleDrive from "./GoogleDrive";

export const GoogleDriveIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgGoogleDrive ref={ref} {...props} />;
});
