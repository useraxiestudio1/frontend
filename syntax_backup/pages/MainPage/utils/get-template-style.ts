import { useTranslation } from "react-i18next";
import { useTypesStore } from "@/stores/typesStore";
import type { FlowType } from "@/types/flow";
import { iconExists } from "@/utils/styleUtils";

export const useGetTemplateStyle = (
  flowData: FlowType,
): { getIcon: () => Promise<string> } => {
  const { t } = useTranslation();
  const types = useTypesStore((state) => state.types);
  const getIcon = async () => {
    if (
      flowData.is_component &&
      flowData.data?.nodes[0].type === "genericNode"
    ) {
      const dataType = flowData.data?.nodes[0].data.type;
      const isGroup = !!flowData.data?.nodes[0].data.node?.flow;
      const icon = flowData.data?.nodes[0].data.node?.icon;
      const name = (await iconExists(dataType, t)) ? dataType : types[dataType];
      const iconName = icon || (isGroup ? "group_components" : name);
      return iconName;
    } else {
      return flowData.icon ?? t("general.workflow");
    }
  };

  return { getIcon };
};
