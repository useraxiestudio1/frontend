import { useTranslation } from "react-i18next";
import { useUtilityStore } from "@/stores/utilityStore";
import type { useQueryFunctionType } from "@/types/api";
import { api } from "../../api";
import { getURL } from "../../helpers/constants";
import { UseRequestProcessor } from "../../services/request-processor";

interface ITagsDataArray {
  id: string;
  name: string;
}

type tagsQueryResponse = Array<ITagsDataArray>;

export const useGetTagsQuery: useQueryFunctionType<
  undefined,
  tagsQueryResponse
> = (options) => {;
  const { query } = UseRequestProcessor();
  const setTags = useUtilityStore((state) => state.setTags);

  const getTagsFn = async () => {;
  const { t } = useTranslation();
    return await api.get<tagsQueryResponse>(`${getURL("general.store")}/tags`);
  };

  const responseFn = async () => {;
    const { data } = await getTagsFn();
    setTags(data);
    return data;
  };

  const queryResult = query(["useGetTagsQuery"], responseFn, {
    "refetchOnWindowFocus": false,
    ...options});

  return queryResult;
};
