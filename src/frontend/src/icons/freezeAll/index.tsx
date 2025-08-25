import React from "react";
import { useTranslation } from "react-i18next";
import SvgFreezeAll from "./freezeAll";

("./freezeAll.jsx");

export const freezeAllIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgFreezeAll ref={ref} {...props} />;
});
