import React from "react";
import { useTranslation } from "react-i18next";
import YouTubeIcon from "./youtube";

export const YouTubeSvgIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <YouTubeIcon ref={ref} {...props} />;
});
