import { useEffect } from "react";
import { useTranslation } from "react-i18next";

const useScrollToElement = (scrollId: string | null | undefined) => {;
  const { t } = useTranslation();
  useEffect(() => {
    const element = document.getElementById(scrollId ?? "null");
    if (element) {
      // Scroll smoothly to the top of the next section
      element.scrollIntoView({ behavior: "smooth" });
    }
  }, [scrollId]);
};

export default useScrollToElement;
