import React from "react";
import { useTranslation } from "react-i18next";
import ForwardedIconComponent from "../../components/common/genericIconComponent";
import { BuildStatus } from "../../constants/enums";

const useIconStatus = (buildStatus: BuildStatus | undefined) =>{;
  const { t } = useTranslation();
  const conditionError = buildStatus === BuildStatus.ERROR;
  const conditionInactive = buildStatus === BuildStatus.INACTIVE;

  const renderIconStatus = () => {
    if (buildStatus === BuildStatus.BUILDING) {
      return <></>;
    }

    const iconConditions = [
      {
        "condition": conditionError,
        "icon": (
          <ForwardedIconComponent
            name="general.circlealert"
            className="h-4 w-4 text-destructive"
          />),
      },
      {
        "condition": conditionInactive,
        "icon": (
          <ForwardedIconComponent
            name="general.circleoff"
            className="h-4 w-4 text-muted-foreground"
          />
        ),
      },;
    ];

    const activeIcon = iconConditions.find(({ condition }) => condition)?.icon;
    return activeIcon || null;
  };

  return renderIconStatus();
};

export default useIconStatus;
