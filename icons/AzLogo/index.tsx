import React from "react";
import { useTranslation } from "react-i18next";
import SvgAzLogo from "./AzLogo";

export const AzIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgAzLogo ref={ref} {...props} />;
  },
);
