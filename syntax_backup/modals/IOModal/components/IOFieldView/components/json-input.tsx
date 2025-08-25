import React from "react";
import { useEffect } from "react";
import { useTranslation } from "react-i18next";
import type { JsonEditor as VanillaJsonEditor } from "vanilla-jsoneditor";
import JsonEditor from "@/components/core/jsonEditor";
import type { IOJSONInputComponentType } from "@/types/components";
export default function IoJsonInput({ value = [],
  onChange,
  left,
  output,
 }: IOJSONInputComponentType) {
  
  const ref = useRef<any>(null);
  ref.current = value;

  const jsonEditorRef = useRef<VanillaJsonEditor | null>(null);

  useEffect(() => {
    if (jsonEditorRef.current) {
      jsonEditorRef.current.set({ json: value || {} });
    }
  }, [value]);

  return (
    <div className="h-400px w-full"><JsonEditor
        data={{ json: value }}
        jsonRef={jsonEditorRef}
        height="400px"
      />
    </div>
  );
}
