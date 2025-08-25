import React from "react";
import { useTranslation } from "react-i18next";
import SvgSpiderIcon from "./SpiderIcon";

export const SpiderIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSpiderIcon ref={ref} {...props} />;
});
