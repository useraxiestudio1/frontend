import React from "react";
import { useTranslation } from "react-i18next";
import SvgYCombinatorLogo from "./YCombinatorLogo";

export const HackerNewsIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgYCombinatorLogo ref={ref} {...props} />;
});
