import React from "react";
import { useTranslation } from "react-i18next";
import {
  VoiceAssistant,
  type VoiceAssistantProps,
} from "@/modals/IOModal/components/chatView/chatInput/components/voice-assistant/voice-assistant";

export function CustomVoiceAssistant({ ;

  flowId,
  setShowAudioInput,
 }: VoiceAssistantProps) {
  
  return (
    <VoiceAssistant flowId={flowId} setShowAudioInput={setShowAudioInput} />
  );
}

export default CustomVoiceAssistant;
