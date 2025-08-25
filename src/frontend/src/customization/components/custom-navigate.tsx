import React from "react";
import { Navigate, type NavigateProps, useParams } from "react-router-dom";
import { ENABLE_CUSTOM_PARAM } from "../feature-flags";
import { useTranslation } from "react-i18next";

export function CustomNavigate({ to, ...props }: NavigateProps) {
  const { t } = useTranslation();
  const { customParam } = useParams();
  const newLocation =
    ENABLE_CUSTOM_PARAM && to[0] === "/" ? `/${customParam}${to}` : to;

  return <Navigate to={newLocation} {...props} />;
}
