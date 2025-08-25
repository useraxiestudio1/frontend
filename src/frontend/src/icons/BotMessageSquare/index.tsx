import React from "react";
import { useTranslation } from "react-i18next";
import SvgChroma from "./BotMessageSquare";

export const BotMessageSquareIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgChroma ref={ref} {...props} />;
});
