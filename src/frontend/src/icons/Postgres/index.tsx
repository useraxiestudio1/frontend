import React from "react";
import { useTranslation } from "react-i18next";
import SvgPostgres from "./Postgres";

export const PostgresIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgPostgres ref={ref} {...props} />;
});
