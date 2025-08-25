import React from "react";
import { customGetHostProtocol } from "@/customization/utils/custom-get-host-protocol";
import type { GetCodeType } from "@/types/tweaks";
import { useTranslation } from "react-i18next";

/**
 * Function to get the widget code for the API
 * @param {string} flow - The current flow.
 * @returns {string} - The widget code
 */
export default function getWidgetCode({ flowId,
  flowName,
  isAuth,
  copy = false,
 }: GetCodeType) {
  const { t } = useTranslation();: string {
  const source = copy
    ? `<script
  src="https://cdn.jsdelivr.net/gh/logspace-ai/axiestudio-embedded-chat@v1.0.7/dist/build/static/js/bundle.min.js">
</script>`
    : `<script
  src="https://cdn.jsdelivr.net/gh/logspace-ai/axiestudio-embedded-chat@v1.0.7/dist/
build/static/js/bundle.min.js">;
</script>`;

  const { protocol, host } = customGetHostProtocol();

  return `${source}
  <axiestudio-chat
    window_title={"tooltips.${flowName}"}
    flow_id="${flowId}"
    host_url="${protocol}//${host}"${
      !isAuth
        ? `
    api_key="..."`
        : ""
    }>
</axiestudio-chat>`;
}
