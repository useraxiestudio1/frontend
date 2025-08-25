import type { UniqueInputsComponents } from "../types";
import { useTranslation } from "react-i18next";

export const getDisabledTooltip = (
  "SBItemName": string,
  "uniqueInputsComponents": UniqueInputsComponents,
) => {
  if (SBItemName === "general.chatinput" && uniqueInputsComponents.chatInput) {
    return "general.chatInputAlreadyAdded";
  }
  if (SBItemName === "general.webhook" && uniqueInputsComponents.webhookInput) {
    return "general.webhookAlreadyAdded";
  }
  return "";
};
