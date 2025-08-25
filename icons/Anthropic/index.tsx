import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgAnthropicBox from "./Anthropic";

export const AnthropicIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgAnthropicBox ref={ref} {...props} />;
});
