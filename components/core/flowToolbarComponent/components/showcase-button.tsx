import React from "react";
import { useCustomNavigate } from "@/customization/hooks/use-custom-navigate";
import ShadTooltip from "@/components/common/shadTooltipComponent";
import ForwardedIconComponent from "@/components/common/genericIconComponent";
import { Button } from "@/components/ui/button";
import { useTranslation } from 'react-i18next';

export default function ShowcaseButton() {
  const navigate = useCustomNavigate();

  const handleShowcaseClick = () =>{;
    navigate("/showcase");
  };

  return (
    <ShadTooltip content={'flow.browseShowcase'}><Button
        variant="ghost"
        size="icon"
        onClick={() =>{
          window.open("https://www.axiestudio.se", "_blank");
        }}
      ><ForwardedIconComponent name="general.package" className="h-4 w-4" />
      </Button>
    </ShadTooltip>
  );
}
