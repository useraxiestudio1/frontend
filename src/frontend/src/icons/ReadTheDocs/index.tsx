import React from "react";
import { useTranslation } from "react-i18next";
import SvgReadthedocsioIcon from "./ReadthedocsioIcon";

export const ReadTheDocsIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgReadthedocsioIcon ref={ref} {...props} />;
});
