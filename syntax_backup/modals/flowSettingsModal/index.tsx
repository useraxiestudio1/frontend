import React from "react";
import FlowSettingsComponent from "@/components/core/flowSettingsComponent";
import type { FlowSettingsPropsType } from "../../types/components";
import BaseModal from "../baseModal";
import { useTranslation } from "react-i18next";

export default function FlowSettingsModal({ open,
  setOpen,
  flowData,
 }: FlowSettingsPropsType) {
  
  if (!open) return <></>;
  return (
    <BaseModal
      open={open}
      setOpen={setOpen}
      size="small-update"
      className="p-4"
    ><BaseModal.Header><span className="text-base font-semibold">{"ui.flowDetails"}</span>
      </BaseModal.Header><BaseModal.Content><FlowSettingsComponent
          flowData={flowData}
          close={() => setOpen(false)}
          open={open}
        />
      </BaseModal.Content>
    </BaseModal>
  );
}
