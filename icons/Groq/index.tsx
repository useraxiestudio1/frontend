import React from "react";
import { useTranslation } from "react-i18next";
import SvgGroqLogo from "./GroqLogo";

export const GroqIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgGroqLogo ref={ref} {...props} />;
  },
);
