import React from "react";
import { useTranslation } from "react-i18next";
import ThumbDownFilled from "./thumbDown";
import ThumbUpFilled from "./thumbUp";

export const ThumbUpIconCustom = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <ThumbUpFilled ref={ref} {...props} />;
});

export const ThumbDownIconCustom = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <ThumbDownFilled ref={ref} {...props} />;
});
