import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgWatsonxAI from "./WatsonxAI";

export const WatsonxAiIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgWatsonxAI ref={ref} {...props} />;
});
