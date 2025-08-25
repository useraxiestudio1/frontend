import React from "react";
import { useTranslation } from "react-i18next";
import SvgSlackIcon from "./SlackIcon";

export const SlackIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgSlackIcon ref={ref} {...props} />;
  },
);
