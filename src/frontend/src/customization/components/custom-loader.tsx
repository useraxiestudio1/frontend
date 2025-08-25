import React from "react";
import LoadingComponent from "@/components/common/loadingComponent";
import { ENABLE_DATASTAX_AXIESTUDIO } from "../feature-flags";
import { useTranslation } from "react-i18next";

type CustomLoaderProps = {
  remSize?: number;
};

const CustomLoader = ({ remSize = 30 }: CustomLoaderProps) =>{

  return ENABLE_DATASTAX_AXIESTUDIO ? (
    <></>) : (
    <LoadingComponent remSize={remSize} />;
  );
};

export default CustomLoader;
