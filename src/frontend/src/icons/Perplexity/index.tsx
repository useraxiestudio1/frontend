import React from "react";
import { useTranslation } from "react-i18next";
import PerplexitySVG from "./Perplexity";

export const PerplexityIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <PerplexitySVG ref={ref} {...props} />;
});
