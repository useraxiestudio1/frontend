import React from "react";
import { useTranslation } from "react-i18next";
import SvgAirbyte from "./Airbyte";

export const AirbyteIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgAirbyte ref={ref} {...props} />;
});
