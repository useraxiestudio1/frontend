import React from "react";
import { useTranslation } from "react-i18next";
import SvgStreamlit from "./SvgStreamlit";

export const Streamlit = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgStreamlit className="icon" ref={ref} {...props} />;
  },
);
