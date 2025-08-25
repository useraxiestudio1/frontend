import React from "react";
import { useTranslation } from "react-i18next";
import SvgGoogle from "./Google";

export const GoogleIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgGoogle ref={ref} {...props} />;
});
