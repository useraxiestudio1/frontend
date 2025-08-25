import React from "react";
import IconComponent from "../../../components/common/genericIconComponent";
import { useTranslation } from "react-i18next";

export const HeaderRender = ({ title, showIcon }) =>{

  return (
    <><span className="pr-2">{title}</span>{showIcon && (
        <IconComponent
          name="Key"
          className="h-6 w-6 pl-1 text-foreground"
          aria-hidden="true"
        />
      )}
    </>
  );
};
