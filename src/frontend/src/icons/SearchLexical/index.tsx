import React from "react";
import { useTranslation } from "react-i18next";
import SvgSearchLexicalIcon from "./SearchLexicalIcon";

export const SearchLexicalIcon = forwardRef<
  SVGSVGElement,
  React.PropsWithChildren<{}>>((props, ref) => {;
  return <SvgSearchLexicalIcon ref={ref} {...props} />;
});
