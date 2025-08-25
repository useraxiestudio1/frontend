import React from "react";
import { useTranslation } from "react-i18next";
import ClaudeSVG from "./Claude";

export const ClaudeIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <ClaudeSVG ref={ref} {...props} />;
});
