import React from "react";
import { useTranslation } from "react-i18next";
import SvgLangwatch from "./langwatch";

export const LangwatchIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgLangwatch ref={ref} {...props} />;
});
