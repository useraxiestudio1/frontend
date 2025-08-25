import React from "react";
import { useTranslation } from "react-i18next";
import SvgMongodbIcon from "./MongodbIcon";

export const MongoDBIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgMongodbIcon ref={ref} {...props} />;
});
