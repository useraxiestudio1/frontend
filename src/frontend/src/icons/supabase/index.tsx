import React from "react";
import { useTranslation } from "react-i18next";
import SvgSupabaseIcon from "./SupabaseIcon";

export const SupabaseIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSupabaseIcon ref={ref} {...props} />;
});
