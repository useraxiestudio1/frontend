import React from "react";
import { useTranslation } from "react-i18next";
import SvgPython from "./Python";

export const PythonIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgPython ref={ref} {...props} />;
});
