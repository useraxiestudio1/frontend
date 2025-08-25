import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import ComposioIconSVG from "./composio";

export const ComposioIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <ComposioIconSVG ref={ref} {...props} />;
});
