import { useTranslation } from 'react-i18next';

const NoResultsMessage = ({
  onClearSearch,
  message,
  clearSearchText,
  additionalText,
}: {
  onClearSearch: () => void;
  message?: string;
  clearSearchText?: string;
  additionalText?: string;
}) => {
  const { t } = useTranslation();
  const defaultMessage = t('flow.noComponentsFound');
  const defaultClearText = t('flow.clearSearch');
  const defaultAdditionalText = t('flow.orFilterAndTry');

  return (
    <div className="flex h-full flex-col items-center justify-center p-3 text-center">
      <p className="text-sm text-secondary-foreground">
        {message || defaultMessage}{" "}
        <a
          className="cursor-pointer underline underline-offset-4"
          onClick={onClearSearch}
        >
          {clearSearchText || defaultClearText}
        </a>{" "}
        {additionalText || defaultAdditionalText}
      </p>
    </div>
  );
};

export default NoResultsMessage;
