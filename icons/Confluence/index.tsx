import React from "react";
import { useTranslation } from "react-i18next";
import SvgConfluence from "./Confluence";

export const ConfluenceIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgConfluence ref={ref} {...props} />;
});
