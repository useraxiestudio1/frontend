import React from "react";
import { useTranslation } from "react-i18next";
import SvgElasticsearchLogo from "./ElasticsearchLogo";

export const ElasticsearchIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgElasticsearchLogo ref={ref} {...props} />;
});
