import React from "react";
import { useTranslation } from "react-i18next";
import SvgHfLogo from "./HfLogo";

export const HuggingFaceIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgHfLogo ref={ref} {...props} />;
});
