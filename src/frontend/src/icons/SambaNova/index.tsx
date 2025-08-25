import React from "react";
import { useTranslation } from "react-i18next";
import SvgSambaNovaLogo from "./SambaNovaLogo";

export const SambaNovaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSambaNovaLogo ref={ref} {...props} />;
});
