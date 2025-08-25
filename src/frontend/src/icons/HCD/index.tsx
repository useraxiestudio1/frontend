import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import HCDSVG from "./HCD";

export const HCDIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <HCDSVG ref={ref} {...props} />;
  },
);
