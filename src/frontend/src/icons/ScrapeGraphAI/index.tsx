import React from "react";
import { useTranslation } from "react-i18next";
import ScrapeGraphAI from "./ScrapeGraphAI";

export const ScrapeGraph = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <ScrapeGraphAI ref={ref} {...props} />;
});
