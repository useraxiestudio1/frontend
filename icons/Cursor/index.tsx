import React from "react";
import { useTranslation } from "react-i18next";
import CursorSVG from "./Cursor";

export const CursorIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <CursorSVG ref={ref} {...props} />;
});
