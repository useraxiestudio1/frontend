import React from "react";
import { useTranslation } from "react-i18next";
import SvgCouchbaseIcon from "./Couchbase";

export const CouchbaseIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgCouchbaseIcon ref={ref} {...props} />;
});
