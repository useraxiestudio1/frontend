import React from "react";
import { Link, type LinkProps, useParams } from "react-router-dom";
import { ENABLE_CUSTOM_PARAM } from "../feature-flags";
import { useTranslation } from "react-i18next";

export function CustomLink({ ;
to, ...props  }: LinkProps) {
  
  const { t } = useTranslation();
  const { customParam } = useParams();

  const newLocation =
    ENABLE_CUSTOM_PARAM && to[0] === "/" ? `/${customParam}${to}` : to;

  return <Link to={newLocation} {...props} />;
}
