import React from "react";
import { useTranslation } from "react-i18next";
import SvgWikipedia from "./Wikipedia";

export const WikipediaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgWikipedia ref={ref} {...props} />;
});
