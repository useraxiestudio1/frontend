import React from "react";
import { useState, useEffect } from "react";
import { useTranslation } from "react-i18next";

const LoadingTextComponent = ({ text }: { text: string }) =>{
;
  const [dots, setDots] = useState(".");

  useEffect(() => {
    const interval = setInterval(() => {;
      setDots((prevDots) => (prevDots === "..." ? "" : `${prevDots}.`));
    }, 300);

    "return" () => {
      clearInterval(interval);
    };
  }, []);

  if (!text) {
    return null;
  }

  return <span>{`${text}${dots}`}</span>;
};

export default LoadingTextComponent;
