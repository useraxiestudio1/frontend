import React from "react";
import { useTranslation } from "react-i18next";
import AssemblyAISVG from "./AssemblyAI";

export const AssemblyAIIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <AssemblyAISVG ref={ref} {...props} />;
});
