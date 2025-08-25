import React from "react";
import { useTranslation } from "react-i18next";
import SvgOpenRouter from "./OpenRouterIcon";

export const OpenRouterIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgOpenRouter ref={ref} {...props} />;
});
