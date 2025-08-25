import React from "react";
import { useTranslation } from "react-i18next";
import SvgHomeAssistant from "./HomeAssistant";

export const HomeAssistantIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgHomeAssistant ref={ref} {...props} />;
});
