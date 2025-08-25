import React from "react";
import { useTranslation } from "react-i18next";
import SvgEvernoteIcon from "./EvernoteIcon";

export const EvernoteIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgEvernoteIcon ref={ref} {...props} />;
});
