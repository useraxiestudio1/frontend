import React from "react";
import { useTranslation } from "react-i18next";
import CassandraSVG from "./Cassandra";

export const CassandraIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <CassandraSVG ref={ref} {...props} />;
});
