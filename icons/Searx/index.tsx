import React from "react";
import { useTranslation } from "react-i18next";
import SvgSearxLogo from "./SearxLogo";

export const SearxIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgSearxLogo ref={ref} {...props} />;
  },
);
