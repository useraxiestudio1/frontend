import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgPineconeLogo from "./PineconeLogo";

export const PineconeIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgPineconeLogo ref={ref} {...props} />;
});
