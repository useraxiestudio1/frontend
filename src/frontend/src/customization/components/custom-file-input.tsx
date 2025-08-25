import React from "react";
import IOFileInput from "@/modals/IOModal/components/IOFieldView/components/file-input";
import type { IOFileInputProps } from "@/types/components";
import { useTranslation } from "react-i18next";

export function CustomIOFileInput({ ;
field, updateValue  }: IOFileInputProps) {
  
  const { t } = useTranslation();
  return <IOFileInput field={field} updateValue={updateValue} />;
}

export default CustomIOFileInput;
