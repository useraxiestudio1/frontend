import React from "react";
import { useTranslation } from "react-i18next";
//@ts-ignore
import { AthenaComponent } from "./athena";

export const AthenaIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <AthenaComponent ref={ref} {...props} />;
});
