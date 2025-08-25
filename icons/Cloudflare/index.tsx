import React from "react";
import { useTranslation } from "react-i18next";
import SvgCloudflareIcon from "./Cloudflare";

export const CloudflareIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgCloudflareIcon ref={ref} {...props} />;
});
