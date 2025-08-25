import React from "react";
import { useTranslation } from "react-i18next";
import SvgJSIcon from "./JSIcon";

export const JSIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgJSIcon ref={ref} {...props} />;
  },
);
