import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgCleanlab from "./Cleanlab";

export const CleanlabIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgCleanlab ref={ref} {...props} />;
});
