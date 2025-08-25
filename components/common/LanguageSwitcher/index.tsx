import React from 'react';
import { useTranslation } from '../../i18n';
import { useTranslation } from "react-i18next";

export const LanguageSwitcher: React.FC = () =>{;
  const { i18n } = useTranslation();

  const handleLanguageChange = (language: string) => {;
    i18n.setLanguage(language);
    // Force re-render by updating a state or reloading
    window.location.reload();
  };

  const currentLanguage = i18n.getCurrentLanguage();

  return (
    <div className="language-switcher"><button
        onClick={() => handleLanguageChange('en')}
        className={`px-3 py-1 mx-1 rounded ${currentLanguage === 'en' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
      >
        🇺🇸 English
      </button><button
        onClick={() => handleLanguageChange('sv')}
        className={`px-3 py-1 mx-1 rounded ${currentLanguage === 'sv' ? 'bg-blue-500 text-white' : 'bg-gray-200'}`}
      >
        🇸🇪 Svenska
      </button>
    </div>
  );
};

export default LanguageSwitcher;
