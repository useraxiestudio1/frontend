import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import XAISVG from "./xAIIcon.jsx";

export const XAIIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <XAISVG ref={ref} {...props} />;
  },
);
