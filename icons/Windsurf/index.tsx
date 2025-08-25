import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgWindsurf from "./Windsurf";

export const WindsurfIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgWindsurf ref={ref} {...props} />;
});
