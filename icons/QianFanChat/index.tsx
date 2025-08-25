import React from "react";
import { useTranslation } from "react-i18next";
import SvgQianFanChat from "./QianFanChat";

export const QianFanChatIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgQianFanChat ref={ref} {...props} />;
});
