import React from "react";
import { useTranslation } from "react-i18next";
import SvgMidjourneyEmblem from "./MidjourneyEmblem";

export const MidjourneyIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgMidjourneyEmblem ref={ref} {...props} />;
});
