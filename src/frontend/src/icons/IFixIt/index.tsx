import React from "react";
import { useTranslation } from "react-i18next";
import SvgIfixitSeeklogocom from "./IfixitSeeklogoCom";

export const IFixIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgIfixitSeeklogocom ref={ref} {...props} />;
  },
);
