import React from "react";
import { useTranslation } from "react-i18next";
import SvgVertexAi from "./VertexAi";

export const VertexAIIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgVertexAi ref={ref} {...props} />;
});
