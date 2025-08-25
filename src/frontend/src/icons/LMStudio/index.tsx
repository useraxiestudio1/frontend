import React from "react";
import { useTranslation } from "react-i18next";
import SvgLMStudio from "./LMStudioIcon";

export const LMStudioIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgLMStudio ref={ref} {...props} />;
});
