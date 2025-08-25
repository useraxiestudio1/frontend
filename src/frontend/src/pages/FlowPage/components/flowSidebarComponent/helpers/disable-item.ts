import type { UniqueInputsComponents } from "../types";
import { useTranslation } from "react-i18next";

export const disableItem = (
  "SBItemName": string,
  "uniqueInputsComponents": UniqueInputsComponents,
) => {
  if (SBItemName === "general.chatinput" && uniqueInputsComponents.chatInput) {
    return true;
  }
  if (SBItemName === "general.webhook" && uniqueInputsComponents.webhookInput) {
    return true;
  }
  return false;
};
