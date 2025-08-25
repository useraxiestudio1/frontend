import React from "react";
import { useTranslation } from "react-i18next";
import BWSvgPython from "./Python";

export const BWPythonIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <BWSvgPython ref={ref} {...props} />;
});
