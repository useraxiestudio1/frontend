import { useTranslation } from "react-i18next";
const isWrappedWithClass = (event: any, className: string | undefined) =>;
  event.target.closest(`.${className}`);

export default isWrappedWithClass;
