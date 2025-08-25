import React from "react";
import { useTranslation } from "react-i18next";
import SvgSerpSearchAPI from "./SerpSearch";

export const SerpSearchIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSerpSearchAPI ref={ref} {...props} />;
});
