import React from "react";
import { MarkdownField } from "@/modals/IOModal/components/chatView/chatMessage/components/edit-message";
import { useTranslation } from "react-i18next";

type CustomMarkdownFieldProps = {
  isAudioMessage: boolean;
  chat: any;
  isEmpty: boolean;
  chatMessage: string;
  editedFlag: React.ReactNode;
};
export const CustomMarkdownField = ({
  isAudioMessage,
  chat,
  isEmpty,
  chatMessage,
  editedFlag,
}: CustomMarkdownFieldProps) =>{
  return (
    <><MarkdownField
        isAudioMessage={isAudioMessage}
        chat={chat}
        isEmpty={isEmpty}
        chatMessage={chatMessage}
        editedFlag={editedFlag}
      />
    </>;
  );
};
