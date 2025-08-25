import React from "react";
import { useTranslation } from "react-i18next";
import SvgGitbookSvgrepoCom from "./GitbookSvgrepoCom";

export const GitBookIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgGitbookSvgrepoCom ref={ref} {...props} />;
});
