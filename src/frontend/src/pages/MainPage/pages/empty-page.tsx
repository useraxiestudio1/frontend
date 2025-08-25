import { useShallow } from "zustand/react/shallow";
import { useTranslation } from 'react-i18next';
import logoLightSvg from "@/assets/logo_light.svg";
import logoDarkSvg from "@/assets/logo_dark.svg";
import { ForwardedIconComponent } from "@/components/common/genericIconComponent";
import CardsWrapComponent from "@/components/core/cardsWrapComponent";
import { Button } from "@/components/ui/button";
import { DotBackgroundDemo } from "@/components/ui/dot-background";
import { useFolderStore } from "@/stores/foldersStore";
import useFileDrop from "../hooks/use-on-file-drop";



export const EmptyPageCommunity = ({
  setOpenModal,
}: {
  setOpenModal: (open: boolean) => void;
}) => {
  const { t } = useTranslation();
  const folders = useFolderStore(
    useShallow((state) => ({
      folders: state.folders,
    })),
  );

  const handleFileDrop = useFileDrop(undefined);

  return (
    <DotBackgroundDemo>
      <CardsWrapComponent
        dragMessage={t('emptyPage.alreadyHaveFlow')}
        onFileDrop={handleFileDrop}
      >
        <div className="m-0 h-full w-full bg-gradient-to-br from-background via-background to-muted/20 p-0">
          <div className="text-container">
            <div className="relative z-20 flex w-full flex-col items-center justify-center gap-8">
              <div className="flex flex-col items-center gap-6">
                <div className="rounded-2xl bg-card/60 backdrop-blur-sm border border-border/30 p-4 shadow-lg">
                  <img
                    src="/logo192.png"
                    alt="Axie Studio Logo"
                    className="h-8 w-8 object-contain rounded"
                  />
                </div>
                <div className="text-center space-y-3">
                  <h1
                    className="text-3xl font-light text-foreground tracking-tight"
                    data-testid="mainpage_title"
                  >
                    {folders?.folders?.length > 1 ? t('emptyPage.emptyFolder') : t('emptyPage.welcomeTitle')}
                  </h1>
                  <p
                    data-testid="empty-project-description"
                    className="text-base text-muted-foreground max-w-md"
                  >
                    {t('emptyPage.description')}
                  </p>
                </div>
              </div>
              <Button
                onClick={() => setOpenModal(true)}
                id="new-project-btn"
                data-testid="new_project_btn_empty_page"
                className="h-12 px-8 bg-primary hover:bg-primary/90 text-primary-foreground font-medium text-base shadow-lg hover:shadow-xl transition-all duration-200"
              >
                <span className="font-semibold">{t('emptyPage.createNewFlow')}</span>
              </Button>
            </div>
          </div>
        </div>
        <p
          data-testid="empty_page_drag_and_drop_text"
          className="absolute bottom-5 left-0 right-0 mt-4 cursor-default text-center text-xxs text-muted-foreground"
        >
          {t('emptyPage.alreadyHaveFlow')}
        </p>
      </CardsWrapComponent>
    </DotBackgroundDemo>
  );
};

export default EmptyPageCommunity;
