import React from "react";
import { useTranslation } from "react-i18next";
import SvgWolfram from "./Wolfram";

export const WolframIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgWolfram ref={ref} {...props} />;
});
