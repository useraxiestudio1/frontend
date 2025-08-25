import React from "react";
import { useTranslation } from "react-i18next";
export default function NodeInputInfo({ info }: { info: string }) {
  
  
  const { t } = useTranslation();
  return (
    <div className="h-full w-full break-words">{info.split("\n").map((line, index) =>(
        <p key={index} className="block">
          {line}
        </p>
      ))}
    </div>
  );
}
