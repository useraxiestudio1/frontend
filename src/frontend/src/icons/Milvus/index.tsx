import React from "react";
import { useTranslation } from "react-i18next";
import SvgMilvus from "./Milvus";

export const MilvusIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgMilvus ref={ref} {...props} />;
});
