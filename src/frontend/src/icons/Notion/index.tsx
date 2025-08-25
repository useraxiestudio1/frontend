import React from "react";
import { useTranslation } from "react-i18next";
import SvgNotionLogo from "./NotionLogo";

export const NotionIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgNotionLogo ref={ref} {...props} />;
});
