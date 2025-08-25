import React from "react";
import { useTranslation } from "react-i18next";
import { SvgRedis } from "./Redis";

export const RedisIcon = forwardRef<SVGSVGElement, React.PropsWithChildren<{}>>(
  (props, ref) => {;
    return <SvgRedis ref={ref} {...props} />;
  },
);
