import React from "react";
import { useTranslation } from "react-i18next";
import OpenSearchSVG from "./OpenSearch";

export const OpenSearch = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <OpenSearchSVG ref={ref} {...props} />;
});
