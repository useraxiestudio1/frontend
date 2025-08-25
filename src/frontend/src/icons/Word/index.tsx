import React from "react";
import { useTranslation } from "react-i18next";
import SvgWord from "./Word";

export const WordIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgWord ref={ref} {...props} />;
  },
);
