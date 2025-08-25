import React from "react";
import { useTranslation } from "react-i18next";
import SvgExa from "./Exa";

export const ExaIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgExa ref={ref} {...props} />;
  },
);
