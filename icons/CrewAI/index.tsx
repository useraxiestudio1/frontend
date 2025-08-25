import React from "react";
import { useTranslation } from "react-i18next";
import SvgCrewAiIcon from "./CrewAiIcon";

export const CrewAiIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgCrewAiIcon ref={ref} {...props} />;
});
