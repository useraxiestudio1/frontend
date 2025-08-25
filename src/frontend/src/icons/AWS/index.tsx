import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgAWS from "./AWS";

export const AWSIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgAWS ref={ref} {...props} />;
  },
);
