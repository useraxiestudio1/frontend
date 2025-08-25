import React from "react";
import { useTranslation } from "react-i18next";
import SvgLangChainIcon from "./LangChainIcon";

export const LangChainIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgLangChainIcon ref={ref} {...props} />;
});
