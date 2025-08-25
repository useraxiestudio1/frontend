import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import SvgOllama from "./Ollama";

export const OllamaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgOllama ref={ref} {...props} />;
});
