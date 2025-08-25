import React from "react";
import type { IVarHighlightType } from "../../../types/components";
import { useTranslation } from "react-i18next";

export default function varHighlightHTML({ name }: IVarHighlightType) {
  
  const { t } = useTranslation();: string {
  const { t } = useTranslation();
  const html = `<span class="chat-message-highlight">{${name}}</span>`;
  return html;
}
