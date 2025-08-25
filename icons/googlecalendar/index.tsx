import React from "react";
import { useTranslation } from "react-i18next";
import GooglecalendarIconSVG from "./googlecalendar";

export const GooglecalendarIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <GooglecalendarIconSVG ref={ref} {...props} />;
});
