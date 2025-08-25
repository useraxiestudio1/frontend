import React from "react";
import { useTranslation } from "react-i18next";
import OlivyaSVG from "./olivya";

export const OlivyaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <OlivyaSVG ref={ref} {...props} />;
});
