import React, { forwardRef } from "react";
import { useTranslation } from "react-i18next";
import { useDarkStore } from "@/stores/darkStore";
import JigsawStackIconSVG from "./JigsawStackIcon";

export const JigsawStackIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <JigsawStackIconSVG ref={ref} {...props} />;
});
