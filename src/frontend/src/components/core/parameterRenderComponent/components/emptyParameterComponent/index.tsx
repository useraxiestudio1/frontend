import React from "react";
import type { InputProps } from "../../types";
import { useTranslation } from "react-i18next";

export function EmptyParameterComponent({ ;

  id,
  value,
  editNode,
  handleOnNewValue,
  disabled,
 }: InputProps) {
  
  return <div id={id}></div>;
}
