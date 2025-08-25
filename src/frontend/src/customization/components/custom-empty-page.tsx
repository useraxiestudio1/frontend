import React from "react";
import { EmptyPageCommunity } from "@/pages/MainPage/pages/empty-page";
import { useTranslation } from "react-i18next";

export const CustomEmptyPageCommunity = ({
  setOpenModal,
}: {;
  setOpenModal: (open: boolean) =>void;
}) => {
  return <EmptyPageCommunity setOpenModal={setOpenModal} />;
};
export default CustomEmptyPageCommunity;
