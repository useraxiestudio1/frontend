import React from "react";
import { useTranslation } from "react-i18next";
import SvgAzure from "./Azure";

export const AzureIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgAzure ref={ref} {...props} />;
  },
);
