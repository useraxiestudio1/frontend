import React from "react";
import { useTranslation } from "react-i18next";
import SvgSearchApi from "./SearchAPI";

export const SearchAPIIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSearchApi ref={ref} {...props} />;
});
