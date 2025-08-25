import React from "react";
import { useTranslation } from "react-i18next";
import SvgTwelveLogo from "./TwelveLabsLogo";

export const TwelveLabsIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgTwelveLogo ref={ref} {...props} />;
});
