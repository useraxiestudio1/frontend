import { useTranslation } from "react-i18next";
/**
 * enum for the different types of nodes
 * @enum
 */
export enum TypeModal {
  TEXT = 1,
  PROMPT = 2,
}

export enum BuildStatus {
  BUILDING = "general.building",
  TO_BUILD = "TO_BUILD",
  BUILT = "general.built",
  INACTIVE = "status.inactive",
  ERROR = "status.error",
}

export enum InputOutput {
  INPUT = "input",
  OUTPUT = "output",
}

export enum IOInputTypes {
  TEXT = "forms.textinput",
  FILE_LOADER = "general.fileloader",
  KEYPAIR = "forms.keypairinput",
  JSON = "JsonInput",
  STRING_LIST = "forms.stringlistinput",
}

export enum IOOutputTypes {
  TEXT = "forms.textoutput",
  PDF = "forms.pdfoutput",
  CSV = "forms.csvoutput",
  IMAGE = "forms.imageoutput",
  JSON = "JsonOutput",
  KEY_PAIR = "forms.keypairoutput",
  STRING_LIST = "forms.stringlistoutput",
  DATA = "forms.dataoutput",
}

export enum EventDeliveryType {
  STREAMING = "streaming",
  POLLING = "polling",
  DIRECT = "direct",
}
;