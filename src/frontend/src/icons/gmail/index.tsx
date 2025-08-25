import React from "react";
import { useTranslation } from "react-i18next";
import GmailIconSVG from "./gmail";

export const GmailIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <GmailIconSVG ref={ref} {...props} />;
  },
);
