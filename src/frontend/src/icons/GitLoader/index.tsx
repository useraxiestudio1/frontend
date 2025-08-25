import React from "react";
import { useTranslation } from "react-i18next";
import SvgGitLoader from "./GitLoader";

export const GitLoaderIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgGitLoader ref={ref} {...props} />;
});
