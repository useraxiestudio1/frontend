import React from "react";
import { useTranslation } from "react-i18next";
import SvgVectara from "./Vectara";

export const VectaraIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgVectara className="icon" ref={ref} {...props} />;
});
