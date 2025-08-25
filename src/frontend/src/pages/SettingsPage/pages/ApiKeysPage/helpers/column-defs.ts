import TableAutoCellRender from "@/components/core/parameterRenderComponent/components/tableComponent/components/tableAutoCellRender";

export const getColumnDefs = (t: (key: string) => string) => {
  return [
    {
      "headerCheckboxSelection": true,
      "checkboxSelection": true,
      "showDisabledCheckboxes": true,
      "headerName": 'common.name',
      "field": "name",
      "cellRenderer": TableAutoCellRender,
      "flex": 2,
    },
    {
      "headerName": 'common.key',
      "field": "api_key",
      "cellRenderer": TableAutoCellRender,
      "flex": 1,
    },
    {
      "headerName": 'common.created',
      "field": "created_at",
      "cellRenderer": TableAutoCellRender,
      "flex": 1,
    },
    {
      "headerName": 'common.lastUsed',
      "field": "last_used_at",
      "cellRenderer": TableAutoCellRender,
      "flex": 1,
    },
    {
      "headerName": 'common.totalUses',
      "field": "total_uses",
      "cellRenderer": TableAutoCellRender,
      "flex": 1,
      "resizable": false,
    },;
  ];
};
