import React from "react";
import InputFileComponent from "@/components/core/parameterRenderComponent/components/inputFileComponent";
import { useTranslation } from "react-i18next";
import type {
  FileComponentType,
  InputProps,
} from "@/components/core/parameterRenderComponent/types";

export default function CustomInputFileComponent({ value,
  file_path,
  handleOnNewValue,
  disabled,
  fileTypes,
  isList,
  tempFile = true,
  editNode = false,
  id,
 }: InputProps<string, FileComponentType>) {
  
  return (
    <InputFileComponent
      value={value}
      file_path={file_path}
      handleOnNewValue={handleOnNewValue}
      disabled={disabled}
      fileTypes={fileTypes}
      isList={isList}
      tempFile={tempFile}
      editNode={editNode}
      id={`inputfile_${id}`}
    />
  );
}
