import ForwardedIconComponent from "@/components/common/genericIconComponent";
import { Button } from "@/components/ui/button";
import { useFolderStore } from "@/stores/foldersStore";
import { useTranslation } from 'react-i18next';
import { useFileDrop } from "@/hooks/useFileDrop";
import CardsWrapComponent from "@/components/common/cardsWrapComponent";

type EmptyFolderProps = {
  setOpenModal: (open: boolean) => void;
};

export const EmptyFolder = ({ setOpenModal }: EmptyFolderProps) => {
  const { t } = useTranslation();
  const folders = useFolderStore((state) => state.folders);
  const handleFileDrop = useFileDrop(undefined);

  return (
    <CardsWrapComponent
      dragMessage={t('emptyPage.dragMessage')}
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
                  {folders?.length > 1 ? t('emptyPage.emptyProjectTitle') : t('emptyPage.startBuilding')}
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
              {t('emptyPage.createNewFlow')}
            </Button>
          </div>
        </div>
      </div>
    </CardsWrapComponent>
  );
};

export default EmptyFolder;
