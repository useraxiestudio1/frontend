import React from "react";
import { useTranslation } from "react-i18next";
import SvgDuckDuckGo from "./DuckDuckGo";

export const DuckDuckGoIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{ color?: string }>>((props, ref) => {;
  return <SvgDuckDuckGo ref={ref} {...props} />;
});
