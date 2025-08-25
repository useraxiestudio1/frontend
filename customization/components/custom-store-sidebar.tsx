import React from "react";
import { ForwardedIconComponent } from "@/components/common/genericIconComponent";
import { useTranslation } from "react-i18next";

export const CustomStoreSidebar = (
  "hasApiKey": boolean = false,
  "hasStore": boolean = false,
) =>{;
  const { t } = useTranslation();
  const items: Array<{ title: string; href: string; icon: JSX.Element }>= [];

  if (hasApiKey) {
    items.push({
      "title": 'settings.apiKeys',
      "href": "/settings/api-keys",
      "icon": (
        <ForwardedIconComponent
          name="Key"
          className="w-4 flex-shrink-0 justify-start stroke-[1.5]"
        />),
    });
  }

  if (hasStore) {
    items.push({
      "title": 'settings.componentShowcase',
      "href": "/settings/store",
      "icon": (
        <ForwardedIconComponent
          name="general.package"
          className="w-4 flex-shrink-0 justify-start stroke-[1.5]"
        />
      ),
    });
  }

  return items;
};
