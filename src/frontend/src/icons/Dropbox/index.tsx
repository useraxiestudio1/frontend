import React from "react";
import { useTranslation } from "react-i18next";
import SvgDropbox from "./Dropbox";

export const DropboxIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgDropbox ref={ref} {...props} />;
});
