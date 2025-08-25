import React from "react";
import { useTranslation } from "react-i18next";
import SvgClickhouseIcon from "./Clickhouse";

export const ClickhouseIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgClickhouseIcon ref={ref} {...props} />;
});
