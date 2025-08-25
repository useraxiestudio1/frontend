import React from "react";
import { useTranslation } from "react-i18next";
import SvgMetaIcon from "./MetaIcon";

export const MetaIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgMetaIcon ref={ref} {...props} />;
  },
);
