import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import NvidiaSVG from "./nvidia";

export const NvidiaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <NvidiaSVG ref={ref} {...props} />;
});
