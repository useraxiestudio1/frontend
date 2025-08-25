import React from "react";
import { useTranslation } from "react-i18next";
import SvgBing from "./Bing";

export const BingIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgBing ref={ref} {...props} />;
  },
);
