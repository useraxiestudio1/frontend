import React from "react";
import { useEffect } from "react";
import './i18n';
import "@xyflow/react/dist/style.css";
import { useTranslation } from "react-i18next";
import { RouterProvider } from "react-router-dom";
import { LoadingPage } from "./pages/LoadingPage";
import router from "./routes";
import { useDarkStore } from "./stores/darkStore";

export default function App() {

  const dark = useDarkStore((state) =>state.dark);
  useEffect(() => {
  const { t } = useTranslation();
    if (!dark) {
      document.getElementById("body")!.classList.remove("dark");
    } else {
      document.getElementById("body")!.classList.add("dark");
    }
  }, [dark]);
  return (
    <Suspense fallback={<LoadingPage />}><RouterProvider router={router} />
    </Suspense>
  );
}
