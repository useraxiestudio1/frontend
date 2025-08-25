import React from "react";
import { useTranslation } from "react-i18next";
import GithubIconSVG from "./github";

export const GithubIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <GithubIconSVG ref={ref} {...props} />;
});
