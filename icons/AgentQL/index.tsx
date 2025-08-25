import React from "react";
import { useTranslation } from "react-i18next";
import SvgAgentQL from "./AgentQL";

export const AgentQLIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgAgentQL ref={ref} {...props} />;
});
