import React from "react";
import { useTranslation } from "react-i18next";
import SvgWeaviate from "./Weaviate";

export const WeaviateIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgWeaviate ref={ref} {...props} />;
});
