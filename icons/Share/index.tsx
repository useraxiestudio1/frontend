import React from "react";
import { useTranslation } from "react-i18next";
import SvgShare from "./Share";

export const ShareIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgShare ref={ref} {...props} />;
  },
);
