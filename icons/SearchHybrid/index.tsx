import React from "react";
import { useTranslation } from "react-i18next";
import SvgSearchHybridIcon from "./SearchHybridIcon";

export const SearchHybridIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSearchHybridIcon ref={ref} {...props} />;
});
