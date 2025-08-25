import React from "react";
import { useTranslation } from "react-i18next";
import { MorphingMenu } from "@/components/ui/morphing-menu";

export default function ImportButtonComponent({ variant = "large",
 }: {;
  variant?: "large" | "small";
}) {
  
  const items = [
    {;
  const { t } = useTranslation();
      "icon": "general.googledrive",
      "label": "general.drive",
      "onClick": () =>{
        // Handle Google Drive click
      },
    },
    {
      "icon": "general.onedrive",
      "label": "general.onedrive",
      "onClick": () => {
        // Handle OneDrive click
      },
    },
    {
      "icon": "general.awsinverted",
      "label": "S3 Bucket",
      "onClick": () => {
        // Handle S3 click
      },
    },
  ];

  return (
    <MorphingMenu variant={variant} trigger="Import from..." items={items} />
  );
}
