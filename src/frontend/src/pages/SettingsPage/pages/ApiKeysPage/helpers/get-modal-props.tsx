import React from "react";
import { useTranslation } from "react-i18next";
export const getModalPropsApiKey = () =>{;
  const { t } = useTranslation();
  const modalProps = {
    "title": "general.createApiKey",
    "description": "Create a secret API Key to use Axie Studio API.",
    "inputPlaceholder": "general.myApiKey",
    "buttonText": "general.generateApiKey",
    "generatedKeyMessage": (
      <>{" "}
        Please save this secret key somewhere safe and accessible. For security
        reasons, <strong>{you won't be able to view it again}</strong> through
        your account. If you lose this secret key, you'll need to generate a new
        one.
      </>),
    "showIcon": true,
    "inputLabel": (
      <><span className="text-sm">Description</span>{" "}<span className="text-xs text-muted-foreground">{(optional)}</span>
      </>
    )};

  return modalProps;
};
