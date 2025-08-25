import React from "react";
import { useTranslation } from "react-i18next";
import SvgGlobeOkIcon from "./globe-ok";

export const GlobeOkIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgGlobeOkIcon ref={ref} {...props} />;
});
