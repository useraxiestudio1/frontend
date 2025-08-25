import { TwitterLogoIcon } from "@radix-ui/react-icons";
import dynamicIconImports from "lucide-react/dynamicIconImports";
import { lazy } from "react";
import { useTranslation } from "react-i18next";
import { FaApple, FaDiscord, FaGithub } from "react-icons/fa";
import { BotMessageSquareIcon } from "@/icons/BotMessageSquare";
import { fontAwesomeIcons, isFontAwesomeIcon } from "@/icons/fontAwesomeIcons";
import { GradientSave } from "@/icons/GradientSparkles";

const iconCache = new Map<string, any>();

export const BG_NOISE =
  "url(data:image/png;base64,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)";

export const gradients = [
  "bg-gradient-to-br from-gray-800 via-rose-700 to-violet-900",
  "bg-gradient-to-br from-green-200 via-green-300 to-blue-500",
  "bg-gradient-to-br from-yellow-200 via-yellow-400 to-yellow-700",
  "bg-gradient-to-br from-green-200 via-green-400 to-purple-700",
  "bg-gradient-to-br from-blue-100 via-blue-300 to-blue-500",
  "bg-gradient-to-br from-purple-400 to-yellow-400",
  "bg-gradient-to-br from-red-800 via-yellow-600 to-yellow-500",
  "bg-gradient-to-br from-blue-300 via-green-200 to-yellow-300",
  "bg-gradient-to-br from-blue-700 via-blue-800 to-gray-900",
  "bg-gradient-to-br from-green-300 to-purple-400",
  "bg-gradient-to-br from-yellow-200 via-pink-200 to-pink-400",
  "bg-gradient-to-br from-green-500 to-green-700",
  "bg-gradient-to-br from-rose-400 via-fuchsia-500 to-indigo-500",
  "bg-gradient-to-br from-sky-400 to-blue-500",
  "bg-gradient-to-br from-green-200 via-green-400 to-green-500",
  "bg-gradient-to-br from-red-400 via-gray-300 to-blue-500",
  "bg-gradient-to-br from-gray-900 to-gray-600 bg-gradient-to-r",
  "bg-gradient-to-br from-rose-500 via-red-400 to-red-500",
  "bg-gradient-to-br from-fuchsia-600 to-pink-600",
  "bg-gradient-to-br from-emerald-500 to-lime-600",
  "bg-gradient-to-br from-rose-500 to-indigo-700",
  "bg-gradient-to-br bg-gradient-to-tr from-violet-500 to-orange-300",
  "bg-gradient-to-br from-gray-900 via-purple-900 to-violet-600",
  "bg-gradient-to-br from-yellow-200 via-red-500 to-fuchsia-500",
  "bg-gradient-to-br from-sky-400 to-indigo-900",
  "bg-gradient-to-br from-amber-200 via-violet-600 to-sky-900",
  "bg-gradient-to-br from-amber-700 via-orange-300 to-rose-800",
  "bg-gradient-to-br from-gray-300 via-fuchsia-600 to-orange-600",
  "bg-gradient-to-br from-fuchsia-500 via-red-600 to-orange-400",
  "bg-gradient-to-br from-sky-400 via-rose-400 to-lime-400",
  "bg-gradient-to-br from-lime-600 via-yellow-300 to-red-600",
];

/*
Specifications
#FF3276 -> #F480FF
#1A0250 -> #2F10FE
#98F4FE -> #9BFEAA
#F480FF -> #7528FC
#F480FF -> #9BFEAA
#2F10FE -> #9BFEAA
#BB277F -> #050154
#7528FC -> #9BFEAA
#2F10FE -> #98F4FE
*/
export const flowGradients = [
  "linear-gradient(90deg, #FF3276 0%, #F480FF 100%)",
  "linear-gradient(90deg, #1A0250 0%, #2F10FE 100%)",
  "linear-gradient(90deg, #98F4FE 0%, #9BFEAA 100%)",
  "linear-gradient(90deg, #F480FF 0%, #7528FC 100%)",
  "linear-gradient(90deg, #F480FF 0%, #9BFEAA 100%)",
  "linear-gradient(90deg, #2F10FE 0%, #9BFEAA 100%)",
  "linear-gradient(90deg, #BB277F 0%, #050154 100%)",
  "linear-gradient(90deg, #7528FC 0%, #9BFEAA 100%)",
  "linear-gradient(90deg, #2F10FE 0%, #98F4FE 100%)",
];

export const toolModeGradient =
  "linear-gradient(-60deg,var(--tool-mode-gradient-1) 0%,var(--tool-mode-gradient-2) 100%)";

export const swatchColors = [
  "bg-neon-fuschia text-white",
  "bg-digital-orchid text-plasma-purple",
  "bg-plasma-purple text-digital-orchid",
  "bg-electric-blue text-holo-frost",
  "bg-holo-frost text-electric-blue",
  "bg-terminal-green text-cosmic-void",
];

export const nodeColors: { [char: string]: string } = {
  inputs: "#10B981",
  outputs: "#AA2411",
  data: "#198BF6",
  prompts: "#4367BF",
  models: "#ab11ab",
  model_specs: "#6344BE",
  chains: "#FE7500",
  list: "#9AAE42",
  agents: "#903BBE",
  Olivya: "#00413B",
  tools: "#00fbfc",
  memories: "#F5B85A",
  saved_components: "#a5B85A",
  advanced: "#000000",
  chat: "#198BF6",
  thought: "#272541",
  embeddings: "#42BAA7",
  documentloaders: "#7AAE42",
  vectorstores: "#AA8742",
  vectorsearch: "#AA8742",
  textsplitters: "#B47CB5",
  toolkits: "#DB2C2C",
  wrappers: "#E6277A",
  notion: "#000000",
  Notion: "#000000",
  AssemblyAI: "#213ED7",
  assemblyai: "#213ED7",
  helpers: "#31A3CC",
  prototypes: "#E6277A",
  astra_assistants: "#272541",
  langchain_utilities: "#31A3CC",
  output_parsers: "#E6A627",
  // custom_components: "#ab11ab",
  retrievers: "#e6b25a",
  str: "#4F46E5",
  Text: "#4F46E5",
  unknown: "#9CA3AF",
  Document: "#65a30d",
  Data: "#dc2626",
  Message: "#4f46e5",
  number: "#7E22CF",
  Prompt: "#7c3aed",
  Embeddings: "#10b981",
  BaseLanguageModel: "#c026d3",
  LanguageModel: "#c026d3",
  Agent: "#903BBE",
  AgentExecutor: "#903BBE",
  Tool: "#00fbfc",
};

export const nodeColorsName: { [char: string]: string } = {
  // custom_components: "#ab11ab",
  inputs: "emerald",
  outputs: "red",
  data: "sky",
  prompts: "blue",
  models: "fuchsia",
  model_specs: "violet",
  chains: "orange",
  list: "lime",
  agents: "purple",
  tools: "cyan",
  memories: "amber",
  saved_components: "lime",
  advanced: "slate",
  chat: "sky",
  thought: "zinc",
  embeddings: "teal",
  documentloaders: "lime",
  vectorstores: "yellow",
  vectorsearch: "yellow",
  textsplitters: "fuchsia",
  toolkits: "red",
  wrappers: "rose",
  notion: "slate",
  Notion: "slate",
  AssemblyAI: "blue",
  assemblyai: "blue",
  helpers: "cyan",
  prototypes: "rose",
  astra_assistants: "indigo",
  langchain_utilities: "sky",
  output_parsers: "yellow",
  retrievers: "yellow",
  str: "indigo",
  number: "purple",
  Text: "indigo",
  unknown: "gray",
  Document: "lime",
  Data: "red",
  Message: "indigo",
  Prompt: "violet",
  Embeddings: "emerald",
  BaseLanguageModel: "fuchsia",
  LanguageModel: "fuchsia",
  Agent: "purple",
  AgentExecutor: "purple",
  Tool: "cyan",
  BaseChatMemory: "cyan",
  BaseChatMessageHistory: "orange",
  Memory: "orange",
  DataFrame: "pink",
};

export const FILE_ICONS = {
  json: {
    icon: "FileJson",
    color: "text-datatype-indigo dark:text-datatype-indigo-foreground",
  },
  csv: {
    icon: "FileChartColumn",
    color: "text-datatype-emerald dark:text-datatype-emerald-foreground",
  },
  txt: {
    icon: "FileType",
    color: "text-datatype-purple dark:text-datatype-purple-foreground",
  },
  pdf: {
    icon: "File",
    color: "text-datatype-red dark:text-datatype-red-foreground",
  },
};

// Translation function for sidebar bundles
export const getSidebarBundles = (t: (key: string) => string) => [
  { display_name: "components.bundles.aimlApi", name: "aiml", icon: "general.aiml" },
  { display_name: "components.bundles.agentql", name: "agentql", icon: "general.agentql" },
  { display_name: "components.bundles.amazon", name: "amazon", icon: "general.amazon" },
  { display_name: "components.bundles.anthropic", name: "anthropic", icon: "general.anthropic" },
  { display_name: "components.bundles.apify", name: "apify", icon: "Apify" },
  { display_name: "components.bundles.arxiv", name: "arxiv", icon: "arXiv" },
  { display_name: "components.bundles.assemblyai", name: "assemblyai", icon: "general.assemblyai" },
  { display_name: "components.bundles.azure", name: "azure", icon: "general.azure" },
  { display_name: "components.bundles.baidu", name: "baidu", icon: "general.baiduqianfan" },
  { display_name: "components.bundles.bing", name: "bing", icon: "general.bing" },
  { display_name: "components.bundles.cleanlab", name: "cleanlab", icon: "general.cleanlab" },
  { display_name: "components.bundles.cloudflare", name: "cloudflare", icon: "general.cloudflare" },
  { display_name: "components.bundles.cohere", name: "cohere", icon: "general.cohere" },
  { display_name: "components.bundles.composio", name: "composio", icon: "general.composio" },
  { display_name: "components.bundles.confluence", name: "confluence", icon: "general.confluence" },
  { display_name: "components.bundles.crewai", name: "crewai", icon: "general.crewai" },
  { display_name: "components.bundles.datastax", name: "datastax", icon: "general.astradb" },
  { display_name: "components.bundles.deepseek", name: "deepseek", icon: "general.deepseek" },
  { display_name: "components.bundles.docling", name: "docling", icon: "general.docling" },
  { display_name: "components.bundles.duckduckgo", name: "duckduckgo", icon: "general.duckduckgo" },
  { display_name: "components.bundles.embeddings", name: "embeddings", icon: "general.binary" },
  { display_name: "components.bundles.exa", name: "exa", icon: "Exa" },
  { display_name: "components.bundles.firecrawl", name: "firecrawl", icon: "FirecrawlCrawlApi" },
  { display_name: "components.bundles.git", name: "git", icon: "general.gitloader" },
  { display_name: "components.bundles.github", name: "github", icon: "general.github" },
  { display_name: "components.bundles.glean", name: "glean", icon: "general.glean" },
  { display_name: "components.bundles.gmail", name: "gmail", icon: "general.gmail" },
  { display_name: "components.bundles.google", name: "google", icon: "general.google" },
  { display_name: "components.bundles.googlecalendar", name: "googlecalendar", icon: "general.googlecalendar" },
  { display_name: "components.bundles.groq", name: "groq", icon: "general.groq" },
  { display_name: "components.bundles.homeAssistant", name: "homeassistant", icon: "navigation.homeassistant" },
  { display_name: "components.bundles.huggingFace", name: "huggingface", icon: "general.huggingface" },
  { display_name: "components.bundles.ibm", name: "ibm", icon: "general.watsonxai" },
  { display_name: "components.bundles.icosaComputing", name: "icosacomputing", icon: "general.icosa" },
  { display_name: "components.bundles.jigsawstack", name: "jigsawstack", icon: "general.jigsawstack" },
  { display_name: "components.bundles.langchain", name: "langchain_utilities", icon: "general.langchain" },
  { display_name: "components.bundles.langwatch", name: "langwatch", icon: "general.langwatch" },
  { display_name: "components.bundles.lmstudio", name: "lmstudio", icon: "general.lmstudio" },
  { display_name: "components.bundles.maritalk", name: "maritalk", icon: "general.maritalk" },
  { display_name: "components.bundles.mem0", name: "mem0", icon: "Mem0" },
  { display_name: "components.bundles.memories", name: "memories", icon: "Cpu" },
  { display_name: "components.bundles.mistralai", name: "mistral", icon: "general.mistralai" },
  { display_name: "components.bundles.needle", name: "needle", icon: "general.needle" },
  { display_name: "components.bundles.notDiamond", name: "notdiamond", icon: "actions.notdiamond" },
  { display_name: "components.bundles.notion", name: "actions.notion", icon: "actions.notion" },
  { display_name: "components.bundles.novita", name: "novita", icon: "actions.novita" },
  { display_name: "components.bundles.nvidia", name: "nvidia", icon: "general.nvidia" },
  { display_name: "components.bundles.olivya", name: "olivya", icon: "general.olivya" },
  { display_name: "components.bundles.ollama", name: "ollama", icon: "general.ollama" },
  { display_name: "components.bundles.openai", name: "openai", icon: "general.openai" },
  { display_name: "components.bundles.openrouter", name: "openrouter", icon: "general.openrouter" },
  { display_name: "components.bundles.outlook", name: "outlook", icon: "actions.outlook" },
  { display_name: "components.bundles.perplexity", name: "perplexity", icon: "general.perplexity" },
  { display_name: "components.bundles.redis", name: "redis", icon: "general.redis" },
  { display_name: "components.bundles.sambanova", name: "sambanova", icon: "actions.sambanova" },
  { display_name: "components.bundles.scrapegraph", name: "scrapegraph", icon: "general.scrapegraph" },
  { display_name: "components.bundles.searchapi", name: "searchapi", icon: "SearchAPI" },
  { display_name: "components.bundles.serpapi", name: "serpapi", icon: "general.serpsearch" },
  { display_name: "components.bundles.serper", name: "serper", icon: "general.serper" },
  { display_name: "components.bundles.tavily", name: "tavily", icon: "general.tavilyicon" },
  { display_name: "components.bundles.twelvelabs", name: "twelvelabs", icon: "general.twelvelabs" },
  { display_name: "components.bundles.unstructured", name: "unstructured", icon: "general.unstructured" },
  { display_name: "components.bundles.vectara", name: "vectara", icon: "general.vectara" },
  { display_name: "components.bundles.vertexai", name: "vertexai", icon: "general.vertexai" },
  { display_name: "components.bundles.wikipedia", name: "wikipedia", icon: "general.wikipedia" },
  { display_name: "components.bundles.wolframalpha", name: "wolframalpha", icon: "WolframAlphaAPI" },
  { display_name: "components.bundles.xai", name: "xai", icon: "xAI" },
  { display_name: "components.bundles.yahooFinance", name: "yahoosearch", icon: "trending-up" },
  { display_name: "components.bundles.youtube", name: "youtube", icon: "general.youtube" },
  { display_name: "components.bundles.zep", name: "zep", icon: "general.zepmemory" },
];

// Translation function for sidebar categories
export const getSidebarCategories = (t: (key: string) => string) => [
  { display_name: "components.categories.saved", name: "saved_components", icon: "general.gradientsave" },
  { display_name: "components.categories.inputOutput", name: "input_output", icon: "general.cable" },
  { display_name: "components.categories.agents", name: "agents", icon: "Bot" },
  { display_name: "components.categories.models", name: "models", icon: "general.braincog" },
  { display_name: "components.categories.data", name: "data", icon: "general.database" },
  { display_name: "components.categories.vectorStores", name: "vectorstores", icon: "general.layers" },
  { display_name: "components.categories.processing", name: "processing", icon: "general.listfilter" },
  { display_name: "components.categories.logic", name: "logic", icon: "general.arrowrightleft" },
  { display_name: "components.categories.helpers", name: "helpers", icon: "Wand2" },
  { display_name: "components.categories.inputs", name: "inputs", icon: "actions.download" },
  { display_name: "components.categories.outputs", name: "outputs", icon: "actions.upload" },
  { display_name: "components.categories.prompts", name: "prompts", icon: "braces" },
  { display_name: "components.categories.chains", name: "chains", icon: "general.link" },
  { display_name: "components.categories.loaders", name: "documentloaders", icon: "general.paperclip" },
  { display_name: "components.categories.linkExtractors", name: "link_extractors", icon: "Link2" },
  { display_name: "components.categories.outputParsers", name: "output_parsers", icon: "general.compass" },
  { display_name: "components.categories.prototypes", name: "prototypes", icon: "general.flaskconical" },
  { display_name: "components.categories.retrievers", name: "retrievers", icon: "general.filesearch" },
  { display_name: "components.categories.textSplitters", name: "textsplitters", icon: "general.scissors" },
  { display_name: "components.categories.toolkits", name: "toolkits", icon: "Package2" },
  { display_name: "components.categories.tools", name: "tools", icon: "general.hammer" },
];

// Fallback for components that don't use translation yet
export const SIDEBAR_CATEGORIES = [
  { display_name: "general.saved", name: "saved_components", icon: "general.gradientsave" },
  { display_name: "Input / Output", name: "input_output", icon: "general.cable" },
  { display_name: "general.agents", name: "agents", icon: "Bot" },
  { display_name: "general.models", name: "models", icon: "general.braincog" },
  { display_name: "general.data", name: "data", icon: "general.database" },
  { display_name: "general.vectorStores", name: "vectorstores", icon: "general.layers" },
  { display_name: "status.processing", name: "processing", icon: "general.listfilter" },
  { display_name: "general.logic", name: "logic", icon: "general.arrowrightleft" },
  { display_name: "general.helpers", name: "helpers", icon: "Wand2" },
  { display_name: "forms.inputs", name: "inputs", icon: "actions.download" },
  { display_name: "forms.outputs", name: "outputs", icon: "actions.upload" },
  { display_name: "general.prompts", name: "prompts", icon: "braces" },
  { display_name: "general.chains", name: "chains", icon: "general.link" },
  { display_name: "general.loaders", name: "documentloaders", icon: "general.paperclip" },
  { display_name: "general.linkExtractors", name: "link_extractors", icon: "Link2" },
  { display_name: "forms.outputParsers", name: "output_parsers", icon: "general.compass" },
  { display_name: "general.prototypes", name: "prototypes", icon: "general.flaskconical" },
  { display_name: "general.retrievers", name: "retrievers", icon: "general.filesearch" },
  { display_name: "general.textSplitters", name: "textsplitters", icon: "general.scissors" },
  { display_name: "general.toolkits", name: "toolkits", icon: "Package2" },
  { display_name: "general.tools", name: "tools", icon: "general.hammer" },
];

export const SIDEBAR_BUNDLES = [
  { display_name: "AI/ML API", name: "aiml", icon: "general.aiml" },
  { display_name: "general.agentql", name: "agentql", icon: "general.agentql" },
  { display_name: "general.amazon", name: "amazon", icon: "general.amazon" },
  { display_name: "general.anthropic", name: "anthropic", icon: "general.anthropic" },
  { display_name: "Apify", name: "apify", icon: "Apify" },

  { display_name: "arXiv", name: "arxiv", icon: "arXiv" },
  { display_name: "general.assemblyai", name: "assemblyai", icon: "general.assemblyai" },
  { display_name: "general.azure", name: "azure", icon: "general.azure" },
  { display_name: "general.baidu", name: "baidu", icon: "general.baiduqianfan" },
  { display_name: "general.bing", name: "bing", icon: "general.bing" },
  { display_name: "general.cleanlab", name: "cleanlab", icon: "general.cleanlab" },
  { display_name: "general.cloudflare", name: "cloudflare", icon: "general.cloudflare" },
  { display_name: "general.cohere", name: "cohere", icon: "general.cohere" },
  { display_name: "general.composio", name: "composio", icon: "general.composio" },
  { display_name: "general.confluence", name: "confluence", icon: "general.confluence" },
  { display_name: "general.crewai", name: "crewai", icon: "general.crewai" },
  { display_name: "general.datastax", name: "datastax", icon: "general.astradb" },
  { display_name: "general.deepseek", name: "deepseek", icon: "general.deepseek" },
  { display_name: "general.docling", name: "docling", icon: "general.docling" },
  { display_name: "general.duckduckgo", name: "duckduckgo", icon: "general.duckduckgo" },
  { display_name: "general.embeddings", name: "embeddings", icon: "general.binary" },
  { display_name: "Exa", name: "exa", icon: "Exa" },
  { display_name: "general.firecrawl", name: "firecrawl", icon: "FirecrawlCrawlApi" },
  { display_name: "Git", name: "git", icon: "general.gitloader" },
  { display_name: "general.github", name: "github", icon: "general.github" },
  { display_name: "general.glean", name: "glean", icon: "general.glean" },
  { display_name: "general.gmail", name: "gmail", icon: "general.gmail" },
  { display_name: "general.google", name: "google", icon: "general.google" },
  {
    display_name: "general.googlecalendar",
    name: "googlecalendar",
    icon: "general.googlecalendar",
  },
  { display_name: "general.groq", name: "groq", icon: "general.groq" },
  {
    display_name: "navigation.homeAssistant",
    name: "homeassistant",
    icon: "navigation.homeassistant",
  },
  { display_name: "general.huggingFace", name: "huggingface", icon: "general.huggingface" },
  { display_name: "IBM", name: "ibm", icon: "general.watsonxai" },
  { display_name: "general.icosaComputing", name: "icosacomputing", icon: "general.icosa" },
  { display_name: "general.jigsawstack", name: "jigsawstack", icon: "general.jigsawstack" },
  { display_name: "general.langchain", name: "langchain_utilities", icon: "general.langchain" },
  { display_name: "general.langwatch", name: "langwatch", icon: "general.langwatch" },
  { display_name: "general.lmstudio", name: "lmstudio", icon: "general.lmstudio" },
  { display_name: "general.maritalk", name: "maritalk", icon: "general.maritalk" },
  { display_name: "Mem0", name: "mem0", icon: "Mem0" },
  { display_name: "general.memories", name: "memories", icon: "Cpu" },
  { display_name: "general.mistralai", name: "mistral", icon: "general.mistralai" },
  { display_name: "general.needle", name: "needle", icon: "general.needle" },
  { display_name: "actions.notDiamond", name: "notdiamond", icon: "actions.notdiamond" },
  { display_name: "actions.notion", name: "actions.notion", icon: "actions.notion" },
  { display_name: "actions.novita", name: "novita", icon: "actions.novita" },
  { display_name: "general.nvidia", name: "nvidia", icon: "general.nvidia" },
  { display_name: "general.olivya", name: "olivya", icon: "general.olivya" },
  { display_name: "general.ollama", name: "ollama", icon: "general.ollama" },
  { display_name: "general.openai", name: "openai", icon: "general.openai" },
  { display_name: "general.openrouter", name: "openrouter", icon: "general.openrouter" },
  { display_name: "actions.outlook", name: "outlook", icon: "actions.outlook" },
  { display_name: "general.perplexity", name: "perplexity", icon: "general.perplexity" },
  { display_name: "general.redis", name: "redis", icon: "general.redis" },
  { display_name: "actions.sambanova", name: "sambanova", icon: "actions.sambanova" },
  { display_name: "general.scrapegraphAi", name: "scrapegraph", icon: "general.scrapegraph" },
  { display_name: "SearchApi", name: "searchapi", icon: "SearchAPI" },
  { display_name: "SerpApi", name: "serpapi", icon: "general.serpsearch" },
  { display_name: "general.serper", name: "serper", icon: "general.serper" },
  { display_name: "general.tavily", name: "tavily", icon: "general.tavilyicon" },
  { display_name: "general.twelvelabs", name: "twelvelabs", icon: "general.twelvelabs" },
  { display_name: "general.unstructured", name: "unstructured", icon: "general.unstructured" },
  { display_name: "general.vectara", name: "vectara", icon: "general.vectara" },
  { display_name: "general.vertexAi", name: "vertexai", icon: "general.vertexai" },
  { display_name: "general.wikipedia", name: "wikipedia", icon: "general.wikipedia" },
  {
    display_name: "general.wolframalpha",
    name: "wolframalpha",
    icon: "WolframAlphaAPI",
  },
  { display_name: "xAI", name: "xai", icon: "xAI" },
  { display_name: "Yahoo! Finance", name: "yahoosearch", icon: "trending-up" },
  { display_name: "general.youtube", name: "youtube", icon: "general.youtube" },
  { display_name: "Zep", name: "zep", icon: "general.zepmemory" },
];

export const categoryIcons: Record<string, string> = {
  saved_components: "general.gradientsave",
  input_output: "general.cable",
  inputs: "actions.download",
  outputs: "actions.upload",
  prompts: "general.braces",
  data: "general.database",
  models: "general.braincircuit",
  helpers: "Wand2",
  vectorstores: "general.layers",
  embeddings: "general.binary",
  agents: "Bot",
  astra_assistants: "general.sparkles",
  chains: "general.link",
  documentloaders: "general.paperclip",
  langchain_utilities: "general.pocketknife",
  link_extractors: "Link2",
  memories: "Cpu",
  output_parsers: "general.compass",
  prototypes: "general.flaskconical",
  retrievers: "general.filesearch",
  textsplitters: "general.scissors",
  toolkits: "Package2",
  tools: "general.hammer",
  custom: "actions.edit",
  custom_components: "general.gradientinfinity",
};

// Translation-aware category to icon mapping
export const getCategoryIconMap = (t?: (key: string) => string): Record<string, string> => {
  if (!t) {
    // Fallback to English keys when no translation function is provided
    return {
      //Category Icons - English fallback
      input_output: "general.cable",
      inputs: "actions.download",
      outputs: "actions.upload",
      prompts: "general.braces",
      data: "general.database",
      models: "general.braincog",
      helpers: "Wand2",
      vectorstores: "general.layers",
      embeddings: "general.binary",
      agents: "Bot",
      astra_assistants: "general.sparkles",
      chains: "general.link",
      documentloaders: "general.paperclip",
      langchain_utilities: "general.pocketknife",
      link_extractors: "Link2",
      memories: "Cpu",
      output_parsers: "general.compass",
      prototypes: "general.flaskconical",
      retrievers: "general.filesearch",
      textsplitters: "general.scissors",
      toolkits: "Package2",
      tools: "general.hammer",
      custom_components: "general.gradientinfinity",
      ChatInput: "general.messagessquare",
      ChatOutput: "general.messagessquare",
    };
  }

  // Translation-aware mapping
  return {
    //Category Icons - Translated
    ["components.categories.inputOutput"]: "general.cable",
    ["components.categories.inputs"]: "actions.download",
    ["components.categories.outputs"]: "actions.upload",
    ["components.categories.prompts"]: "general.braces",
    ["components.categories.data"]: "general.database",
    ["components.categories.models"]: "general.braincog",
    ["components.categories.helpers"]: "Wand2",
    ["components.categories.vectorStores"]: "general.layers",
    embeddings: "general.binary", // Keep as is - not in categories
    ["components.categories.agents"]: "Bot",
    astra_assistants: "general.sparkles", // Keep as is - not in categories
    ["components.categories.chains"]: "general.link",
    ["components.categories.loaders"]: "general.paperclip",
    langchain_utilities: "general.pocketknife", // Keep as is - not in categories
    ["components.categories.linkExtractors"]: "Link2",
    memories: "Cpu", // Keep as is - not in categories
    ["components.categories.outputParsers"]: "general.compass",
    ["components.categories.prototypes"]: "general.flaskconical",
    ["components.categories.retrievers"]: "general.filesearch",
    ["components.categories.textSplitters"]: "general.scissors",
    ["components.categories.toolkits"]: "Package2",
    ["components.categories.tools"]: "general.hammer",
    custom_components: "general.gradientinfinity", // Keep as is - not in categories
    ChatInput: "general.messagessquare",
    ChatOutput: "general.messagessquare",
    // Also include English keys as fallback
    input_output: "general.cable",
    inputs: "actions.download",
    outputs: "actions.upload",
    prompts: "general.braces",
    data: "general.database",
    models: "general.braincog",
    helpers: "Wand2",
    vectorstores: "general.layers",
    agents: "Bot",
    chains: "general.link",
    documentloaders: "general.paperclip",
    link_extractors: "Link2",
    output_parsers: "general.compass",
    prototypes: "general.flaskconical",
    retrievers: "general.filesearch",
    textsplitters: "general.scissors",
    toolkits: "Package2",
    tools: "general.hammer",
  };
};

export const nodeIconToDisplayIconMap: Record<string, string> = {
  //Category Icons
  input_output: "general.cable",
  inputs: "actions.download",
  outputs: "actions.upload",
  prompts: "general.braces",
  data: "general.database",
  models: "general.braincog",
  helpers: "Wand2",
  vectorstores: "general.layers",
  embeddings: "general.binary",
  agents: "Bot",
  astra_assistants: "general.sparkles",
  chains: "general.link",
  documentloaders: "general.paperclip",
  langchain_utilities: "general.pocketknife",
  link_extractors: "Link2",
  memories: "Cpu",
  output_parsers: "general.compass",
  prototypes: "general.flaskconical",
  retrievers: "general.filesearch",
  textsplitters: "general.scissors",
  toolkits: "Package2",
  tools: "general.hammer",
  custom_components: "general.gradientinfinity",
  ChatInput: "general.messagessquare",
  ChatOutput: "general.messagessquare",
  //Integration Icons
  Outlook: "actions.outlook",
  AIML: "general.aiml",
  AgentQL: "general.agentql",
  LanguageModels: "general.braincircuit",
  EmbeddingModels: "general.binary",
  AirbyteJSONLoader: "general.airbyte",
  AmazonBedrockEmbeddings: "AWS",
  Amazon: "AWS",
  arXiv: "general.arxiv",
  assemblyai: "general.assemblyai",
  athenaIcon: "general.athena",
  AzureChatOpenAi: "general.openai",
  AzureOpenAiEmbeddings: "general.azure",
  AzureOpenAiModel: "general.azure",
  BaiduQianfan: "general.qianfanchat",
  BingSearchAPIWrapper: "general.bing",
  BingSearchRun: "general.bing",
  ChatAnthropic: "general.anthropic",
  ChatOllama: "general.ollama",
  ChatOllamaModel: "general.ollama",
  ChatOpenAI: "general.openai",
  ChatVertexAI: "general.vertexai",
  ChevronsUpDownIcon: "general.chevronsupdown",
  ClearMessageHistory: "general.fileclock",
  CohereEmbeddings: "general.cohere",
  Discord: "general.fadiscord",
  ElasticsearchStore: "general.elasticsearchstore",
  EverNoteLoader: "actions.evernote",
  ExaSearch: "Exa",
  FacebookChatLoader: "actions.facebookmessenger",
  FAISS: "general.meta",
  FaissSearch: "general.meta",
  FirecrawlCrawlApi: "general.firecrawl",
  FirecrawlExtractApi: "general.firecrawl",
  FirecrawlMapApi: "general.firecrawl",
  FirecrawlScrapeApi: "general.firecrawl",
  GitbookLoader: "actions.gitbook",
  GoogleGenerativeAI: "general.googlegenerativeai",
  GoogleSearchAPI: "general.google",
  GoogleSearchAPIWrapper: "general.google",
  GoogleSearchResults: "general.google",
  GoogleSearchRun: "general.google",
  GoogleSerperAPI: "general.google",
  group_components: "general.gradientungroup",
  HNLoader: "general.hackernews",
  HuggingFaceEmbeddings: "general.huggingface",
  HuggingFaceHub: "general.huggingface",
  IFixitLoader: "general.ifixit",
  ListFlows: "general.group",
  MistralAI: "general.mistral",
  MongoDBAtlasVectorSearch: "general.mongodb",
  MongoDBChatMessageHistory: "general.mongodb",
  notion: "actions.notion",
  NotionDirectoryLoader: "actions.notion",
  NotDiamond: "actions.notdiamond",
  Notify: "general.bell",
  novita: "actions.novita",
  OllamaEmbeddings: "general.ollama",
  OpenAIEmbeddings: "general.openai",
  PostgresChatMessageHistory: "general.postgres",
  Qdrant: "general.qdrant",
  RedisSearch: "general.redis",
  Share3: "general.share",
  Share4: "Share2",
  SlackDirectoryLoader: "general.slack",
  SpiderTool: "general.spider",
  SupabaseVectorStore: "general.supabase",
  TavilyIcon: "general.tavily",
  VertexAIEmbeddings: "general.vertexai",
  WikipediaAPIWrapper: "WikipediaAPI",
  WikipediaQueryRun: "WikipediaAPI",
  WolframAlphaAPI: "general.wolfram",
  WolframAlphaAPIWrapper: "general.wolfram",
  WolframAlphaQueryRun: "general.wolfram",

  //Node Icons
  model_specs: "general.filesliders",
  advanced: "Laptop2",
  chat: "general.messagecircle",
  saved_components: "general.gradientsave",
  vectorsearch: "general.textsearch",
  wrappers: "general.gift",
  unknown: "general.helpcircle",
  custom: "actions.edit",
  ThumbDownIconCustom: "general.thumbdowncustom",
  ThumbUpIconCustom: "general.thumbupcustom",
  ScrapeGraphAI: "general.scrapegraph",
  ScrapeGraphSmartScraperApi: "general.scrapegraph",
  ScrapeGraphMarkdownifyApi: "general.scrapegraph",
  note: "actions.stickynote",
};

export const getLucideIconName = (name: string): string => {
  const map = {
    AlertCircle: "circle-alert",
    AlertTriangle: "triangle-alert",
    TerminalSquare: "square-terminal",
    Wand2: "wand-sparkles",
  };
  const kebabCaseName = name
    .replace(/Icon/g, "")
    .replace(/([a-z])([A-Z])/g, "$1-$2")
    .replace(/(\d)/g, "-$1")
    .replace(/\s+/g, "-")
    .toLowerCase();
  return map[name] || kebabCaseName;
};

// Initialize icon mappings based on if we want to support lazy loading for cloud
const iconMappingsPromise = import("../icons/lazyIconImports").then(
  (module) => module.lazyIconsMapping,
);

export const eagerLoadedIconsMap = {
  // Custom icons
  GradientSave: GradientSave,
  BotMessageSquareIcon: BotMessageSquareIcon,

  // React icon
  FaApple: FaApple,
  FaDiscord: FaDiscord,
  FaGithub: FaGithub,
  TwitterLogoIcon: TwitterLogoIcon,
};

export const getCachedIcon = (name: string) => {
  const { t } = useTranslation();
  return iconCache.get(name);
};

export const getNodeIcon = async (name: string, t?: (key: string) => string) => {
  const cacheAndReturn = (icon: any) => {
    iconCache.set(name, icon);
    return icon;
  };

  if (iconCache.has(name)) {
    return iconCache.get(name);
  }

  // Use translation-aware mapping if translation function is provided
  const iconMapping = t ? getCategoryIconMap(t) : nodeIconToDisplayIconMap;
  const iconName = iconMapping[name];

  if (eagerLoadedIconsMap[iconName || name]) {
    return cacheAndReturn(eagerLoadedIconsMap[iconName || name]);
  }

  if (isFontAwesomeIcon(iconName || name)) {
    return cacheAndReturn(fontAwesomeIcons[iconName || name]);
  }

  const iconMappings = await iconMappingsPromise;

  if (iconMappings[iconName || name]) {
    return cacheAndReturn(lazy(iconMappings[iconName || name]));
  }

  const lucideIconName = getLucideIconName(iconName || name);
  if (dynamicIconImports[lucideIconName]) {
    try {
      return cacheAndReturn(lazy(dynamicIconImports[lucideIconName]));
    } catch (_e) {
      // Fall through to next option
    }
  }

  // If all else fails, return a simple empty component
  return cacheAndReturn(
    lazy(() =>
      Promise.resolve({
        default: () => null,
      }),
    ),
  );
};

export const iconExists = async (name: string, t?: (key: string) => string): Promise<boolean> => {
  // Use translation-aware mapping if translation function is provided
  const iconMapping = t ? getCategoryIconMap(t) : nodeIconToDisplayIconMap;
  const iconName = iconMapping[name] || name;
  const iconMappings = await iconMappingsPromise;

  return !!(
    eagerLoadedIconsMap[iconName] ||
    isFontAwesomeIcon(iconName) ||
    iconMappings[iconName] ||
    dynamicIconImports[getLucideIconName(iconName)]
  );
};
