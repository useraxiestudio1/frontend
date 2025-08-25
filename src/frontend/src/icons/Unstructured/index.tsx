import React from "react";
import { useTranslation } from "react-i18next";
import SvgUnstructured from "./Unstructured";

export const UnstructuredIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgUnstructured ref={ref} {...props} />;
});
