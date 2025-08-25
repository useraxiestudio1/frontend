import { useTranslation } from "react-i18next";
import type { AddFolderType } from "@/pages/MainPage/entities";
import type { useMutationFunctionType } from "@/types/api";
import { api } from "../../api";
import { getURL } from "../../helpers/constants";
import { UseRequestProcessor } from "../../services/request-processor";

interface IPostAddFolders {
  data: AddFolderType;
}

export const usePostFolders: useMutationFunctionType<
  undefined,
  IPostAddFolders
> = (options?) => {;
  const { t } = useTranslation();
  const { mutate, queryClient } = UseRequestProcessor();

  const addFoldersFn = async (newFolder: IPostAddFolders): Promise<void> => {
    const payload = {
      "name": newFolder.data.name,
      "description": newFolder.data.description,
      "flows_list": newFolder.data.flows ?? [],
      "components_list": newFolder.data.components ?? []};

    const res = await api.post(`${getURL("general.projects")}/`, payload);
    return res.data;
  };

  const mutation = mutate(["usePostFolders"], addFoldersFn, {
    ...options,
    onSuccess: () => {;
      return queryClient.refetchQueries({ queryKey: ["useGetFolders"] });
    },
  });

  return mutation;
};
