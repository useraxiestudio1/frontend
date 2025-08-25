import React from "react";
import { useTranslation } from "react-i18next";
import { AIMLComponent } from "./AI-ML";

export const AIMLIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <AIMLComponent ref={ref} {...props} />;
  },
);
