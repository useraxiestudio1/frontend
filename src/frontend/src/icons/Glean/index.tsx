import React from "react";
import { useTranslation } from "react-i18next";
import SvgGlean from "./Glean";

export const GleanIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgGlean ref={ref} {...props} />;
  },
);
