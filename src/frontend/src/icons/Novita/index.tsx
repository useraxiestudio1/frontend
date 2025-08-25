import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgNovita from "./novita";

export const NovitaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgNovita ref={ref} {...props} />;
});
