import React from "react";
import { useTranslation } from "react-i18next";
import SvgSearchVectorIcon from "./SearchVectorIcon";

export const SearchVectorIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSearchVectorIcon ref={ref} {...props} />;
});
