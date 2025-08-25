import React from "react";
import { useTranslation } from "react-i18next";
import SvgCohere from "./Cohere";

export const CohereIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgCohere ref={ref} {...props} />;
});
