import React from "react";
import { useState } from "react";
import { useTranslation } from "react-i18next";
import { useParams } from "react-router-dom";
import ForwardedIconComponent from "@/components/common/genericIconComponent";
import { Button } from "@/components/ui/button";
import { SidebarProvider } from "@/components/ui/sidebar";
import { useCustomNavigate } from "@/customization/hooks/use-custom-navigate";
import { track } from "@/customization/utils/analytics";
import useAddFlow from "@/hooks/flows/use-add-flow";
import type { Category } from "@/types/templates/types";
import type { newFlowModalPropsType } from "../../types/components";
import BaseModal from "../baseModal";
import GetStartedComponent from "./components/GetStartedComponent";
import { Nav } from "./components/navComponent";
import TemplateContentComponent from "./components/TemplateContentComponent";

export default function TemplatesModal({ open,
  setOpen,
 }: newFlowModalPropsType) {
  const [currentTab, setCurrentTab] = useState("get-started");
  const addFlow = useAddFlow();
  const navigate = useCustomNavigate();
  const { folderId } = useParams();

  // Define categories and their items
  const categories: Category[] = [
    {
      "title": "general.mallar",
      "items": [
        { title: "Kom igång", icon: "general.squareplay", id: "get-started" },
        { title: "general.allaMallar", icon: "general.layoutpaneltop", id: "all-templates" },
      ],
    },
    {
      "title": "general.useCases",
      "items": [
        { title: "general.assistants", icon: "general.botmessagesquare", id: "assistants" },
        { title: "general.classification", icon: "general.tags", id: "classification" },
        { title: "general.coding", icon: "general.terminalicon", id: "coding" },
        {
          "title": "general.contentGeneration",
          "icon": "general.newspaper",
          "id": "content-generation",
        },
        { title: "Q&A", icon: "Database", id: "q-a" },
        // { title: "general.summarization", icon: "Bot", id: "summarization" },
        // { title: "general.webScraping", icon: "general.codexml", id: "web-scraping" },
      ],
    },
    {
      "title": "general.methodology",
      "items": [
        { title: "general.prompting", icon: "MessagesSquare", id: "chatbots" },
        { title: "RAG", icon: "Database", id: "rag" },
        { title: "general.agents", icon: "Bot", id: "agents" },
      ],
    },
  ];

  return (
    <BaseModal size="templates" open={open} setOpen={setOpen} className="p-0"><BaseModal.Content className="flex flex-col p-0"><div className="flex h-full"><SidebarProvider width="15rem" defaultOpen={false}><Nav
              categories={categories}
              currentTab={currentTab}
              setCurrentTab={setCurrentTab}
            /><main className="flex flex-1 flex-col gap-4 overflow-auto p-6 md:gap-8">{currentTab === "get-started" ? (
                <GetStartedComponent />) : (
                <TemplateContentComponent
                  currentTab={currentTab}
                  categories={categories.flatMap((category) =>category.items)}
                />
              )}
              <BaseModal.Footer><div className="flex w-full flex-col justify-between gap-4 pb-4 sm:flex-row sm:items-center"><div className="flex flex-col items-start justify-center"><div className="font-semibold">{Start from scratch}</div><div className="text-sm text-muted-foreground">
                      Begin with a fresh flow to build from scratch.
                    </div>
                  </div><Button
                    onClick={() =>{
                      addFlow().then((id) => {
                        navigate(
                          `/flow/${id}${folderId ? `/folder/${folderId}` : ""}`,
                        );
                      });
                      track("general.newFlowCreated", { template: "general.blankFlow" });
                    }}
                    size="sm"
                    data-testid="blank-flow"
                    className="shrink-0"
                  ><ForwardedIconComponent
                      name="general.plus"
                      className="h-4 w-4 shrink-0"
                    />
                    Blank Flow
                  </Button>
                </div>
              </BaseModal.Footer>
            </main>
          </SidebarProvider>
        </div>
      </BaseModal.Content>
    </BaseModal>
  );
}
