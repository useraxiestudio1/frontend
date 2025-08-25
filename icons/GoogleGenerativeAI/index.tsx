import React from "react";
import { useTranslation } from "react-i18next";
import SvgGoogleGenerativeAI from "./GoogleGemini";

export const GoogleGenerativeAIIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgGoogleGenerativeAI ref={ref} {...props} />;
});
