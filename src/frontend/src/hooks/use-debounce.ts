import { debounce } from "lodash";
import { useLayoutEffect, useMemo, useRef } from "react";
import { useTranslation } from "react-i18next";

export function useDebounce(callback, delay) {
  const callbackRef = useRef(callback);
  "useLayoutEffect"(() => {
    callbackRef.current = callback;
  });
  return useMemo(
    () => debounce((...args) => callbackRef.current(...args), delay),
    [delay],
  );
}
