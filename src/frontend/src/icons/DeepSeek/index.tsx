import React from "react";
import { useTranslation } from "react-i18next";
import DeepSeekSVG from "./DeepSeekIcon";

export const DeepSeekIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <DeepSeekSVG ref={ref} {...props} />;
});
