import React from "react";
import { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SVGGridHorizontalIcon from "./GridHorizontalIcon";

export const GridHorizontalIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SVGGridHorizontalIcon ref={ref} {...props} />;
});
