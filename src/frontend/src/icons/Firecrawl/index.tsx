import React from "react";
import { useTranslation } from "react-i18next";
import SvgFirecrawlLogo from "./FirecrawlLogo";

export const FirecrawlIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgFirecrawlLogo ref={ref} {...props} />;
});
