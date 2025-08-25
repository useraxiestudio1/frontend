import React from "react";
import { useTranslation } from "react-i18next";
import type { CustomCellEditorProps } from "ag-grid-react";
import InputComponent from "../../../inputComponent";

export default function TableDropdownCellEditor({ value,
  values,
  onValueChange,
  colDef,
  eGridCell,
 }: CustomCellEditorProps & { values: string[] }) {
  
  return (
    <div
      style={{ width: eGridCell.clientWidth }}
      className="flex h-full items-center px-2"
    ><InputComponent
        setSelectedOption={(value) => onValueChange(value)}
        value={value}
        options={values}
        password={false}
        placeholder={"general.selectAnOption"}
        id="apply-to-fields"
      />
    </div>;
  );
}
