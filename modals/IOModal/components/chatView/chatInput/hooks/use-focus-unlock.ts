import { useEffect } from "react";
import { useTranslation } from "react-i18next";

const useFocusOnUnlock = (
  "isBuilding": boolean,
  "inputRef": React.RefObject<HTMLInputElement>,
) => {
  useEffect(() => {
    if (!isBuilding && inputRef.current) {
      inputRef.current.focus();
    }
  }, [isBuilding, inputRef]);

  return inputRef;
};

export default useFocusOnUnlock;
