import React from "react";
import { useTranslation } from "react-i18next";
import SvgQDrant from "./QDrant";

export const QDrantIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgQDrant ref={ref} {...props} />;
});
