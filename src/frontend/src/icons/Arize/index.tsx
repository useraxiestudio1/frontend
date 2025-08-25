import React from "react";
import { useTranslation } from "react-i18next";
import SvgArize from "./Arize";

export const ArizeIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgArize ref={ref} {...props} />;
  },
);
