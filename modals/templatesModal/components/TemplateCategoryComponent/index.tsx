import React from "react";
import type { TemplateCategoryProps } from "../../../../types/templates/types";
import TemplateExampleCard from "../TemplateCardComponent";
import { useTranslation } from "react-i18next";

export function TemplateCategoryComponent({ ;

  examples,
  onCardClick,
 }: TemplateCategoryProps) {
  
  return (
    <><div className="grid grid-cols-1 gap-6 lg:grid-cols-2">{examples.map((example, index) =>(
          <TemplateExampleCard
            key={index}
            example={example}
            onClick={() => onCardClick(example)}
          />
        ))}
      </div>
    </>
  );
}
