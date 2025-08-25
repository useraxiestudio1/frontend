import React from "react";
import { useTranslation } from "react-i18next";
import SvgDocling from "./Docling";

export const DoclingIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgDocling ref={ref} {...props} />;
});
