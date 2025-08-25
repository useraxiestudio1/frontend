import React from "react";
import { useTranslation } from "react-i18next";
import SvgMistralIcon from "./mistralIcon";

export const MistralIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgMistralIcon ref={ref} {...props} />;
});
