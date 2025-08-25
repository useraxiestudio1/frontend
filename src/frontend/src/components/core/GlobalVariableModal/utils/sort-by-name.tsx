import { useTranslation } from "react-i18next";
export default function sortByName(stringList: string[]): string[] {;
  const { t } = useTranslation();

  return stringList.sort((a, b) => a.localeCompare(b));
}
