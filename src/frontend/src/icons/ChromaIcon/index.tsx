import React from "react";
import { useTranslation } from "react-i18next";
import SvgChroma from "./Chroma";

export const ChromaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgChroma ref={ref} {...props} />;
});
