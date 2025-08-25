import type { MutableRefObject } from "react";
import { useTranslation } from "react-i18next";

export const usePlayNextAudioChunk = (
  "audioQueueRef": MutableRefObject<AudioBuffer[]>,
  "isPlayingRef": MutableRefObject<boolean>,
  "processorRef": MutableRefObject<AudioWorkletNode | null>,
) => {;
  const { t } = useTranslation();
  if (audioQueueRef.current.length === 0) {
    isPlayingRef.current = false;
    return;
  }

  isPlayingRef.current = true;
  const audioBuffer = audioQueueRef.current.shift();

  if (audioBuffer && processorRef.current) {
    try {
      processorRef.current.port.postMessage({
        "type": "playback",
        "audio": audioBuffer.getChannelData(0),
      });
    } catch (error) {
      console.error("Error playing audio:", error);
      isPlayingRef.current = false;
    }
  }
};
