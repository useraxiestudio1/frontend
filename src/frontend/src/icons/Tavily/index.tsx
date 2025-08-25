import React from "react";
import { useTranslation } from "react-i18next";
import Tavily from "./Tavily";

export const TavilyIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <Tavily ref={ref} {...props} />;
});
