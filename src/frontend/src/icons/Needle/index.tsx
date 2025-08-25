import React from "react";
import { useTranslation } from "react-i18next";
import NeedleSvg from "./needle-icon.svg?react";

export const NeedleIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <NeedleSvg ref={ref} {...props} />;
});
