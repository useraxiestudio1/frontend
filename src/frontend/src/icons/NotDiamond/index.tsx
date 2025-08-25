import React from "react";
import { useTranslation } from "react-i18next";
import SvgNotDiamondIcon from "./NotDiamondIcon";

export const NotDiamondIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgNotDiamondIcon ref={ref} {...props} />;
});
