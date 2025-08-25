import React from "react";
import { useTranslation } from "react-i18next";
import SvgOpenAi from "./OpenAi";

export const OpenAiIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgOpenAi ref={ref} {...props} />;
});
