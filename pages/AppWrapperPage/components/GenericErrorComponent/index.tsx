import TimeoutErrorComponent from "@/components/common/timeoutErrorComponent";
import CustomFetchErrorComponent from "@/customization/components/custom-fetch-error-component";
import { useTranslation } from "react-i18next";

export function GenericErrorComponent({ healthCheckTimeout, fetching, retry }) {
  const { t } = useTranslation();

  switch (healthCheckTimeout) {
    case "serverDown":
      return (
        <CustomFetchErrorComponent
          description={t('errors.fetchErrorDescription')}
          message={t('errors.fetchError')}
          openModal={true}
          setRetry={retry}
          isLoadingHealth={fetching}
        ></CustomFetchErrorComponent>
      );
    case "timeout":
      return (
        <TimeoutErrorComponent
          description={t('errors.timeoutErrorDescription')}
          message={t('errors.timeoutError')}
          openModal={true}
          setRetry={retry}
          isLoadingHealth={fetching}
        ></TimeoutErrorComponent>
      );
    default:
      return <></>;
  }
}
