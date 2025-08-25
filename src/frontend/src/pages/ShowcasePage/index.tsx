import { useTranslation } from "react-i18next";
import { useState, useEffect, useMemo } from "react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { cn } from "@/utils/utils";
import IconComponent from "@/components/common/genericIconComponent";
import ShadTooltip from "@/components/common/shadTooltipComponent";
import { api } from "@/controllers/API/api";
import useAlertStore from "@/stores/alertStore";

interface StoreItem {
  id: string;
  name: string;
  description: string;
  type: "FLOW" | "COMPONENT";
  author: {
    username: string;
  };
  dates: {
    updated: string;
  };
  stats: {
    downloads: number;
    likes: number;
  };
  technical?: {
    private?: boolean;
    last_tested_version?: string;
  };
  tags?: Array<{
    tags_id?: {
      id: string;
      name: string;
    };
  }>;
}

export default function ShowcasePage() {
  const { t } = useTranslation();
  const [searchTerm, setSearchTerm] = useState("");
  const [selectedTags, setSelectedTags] = useState<string[]>([]);
  const [authorFilter, setAuthorFilter] = useState("");
  const [showPrivateOnly, setShowPrivateOnly] = useState(false);
  const [activeTab, setActiveTab] = useState("all");
  const [currentPage, setCurrentPage] = useState(1);
  const [downloadingItems, setDownloadingItems] = useState<Set<string>>(new Set());

  const setErrorData = useAlertStore((state) => state.setErrorData);

  const [storeData, setStoreData] = useState<any>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState<any>(null);

  const itemsPerPage = 24;

  // Filter items based on search term, tags, author, and privacy
  const filteredItems = useMemo(() => {
    if (!storeData) return [];

    let items = [...(storeData.flows || []), ...(storeData.components || [])];

    // Filter by search term
    if (searchTerm) {
      items = items.filter(item =>
        item.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        item.description.toLowerCase().includes(searchTerm.toLowerCase())
      );
    }

    // Filter by tags
    if (selectedTags.length > 0) {
      items = items.filter(item =>
        item.tags?.some(tag => 
          tag.tags_id?.name && selectedTags.includes(tag.tags_id.name)
        )
      );
    }

    // Filter by author
    if (authorFilter) {
      items = items.filter(item =>
        item.author.username.toLowerCase().includes(authorFilter.toLowerCase())
      );
    }

    // Filter by privacy
    if (showPrivateOnly) {
      items = items.filter(item => item.technical?.private);
    }

    // Filter by type
    if (activeTab === "flows") {
      items = items.filter(item => item.type === "FLOW");
    } else if (activeTab === "components") {
      items = items.filter(item => item.type === "COMPONENT");
    }

    return items;
  }, [storeData, searchTerm, selectedTags, authorFilter, showPrivateOnly, activeTab]);

  // Pagination
  const totalPages = Math.ceil(filteredItems.length / itemsPerPage);
  const paginatedItems = filteredItems.slice(
    (currentPage - 1) * itemsPerPage,
    currentPage * itemsPerPage
  );

  // Get unique tags for filter
  const allTags = useMemo(() => {
    if (!storeData) return [];
    const items = [...(storeData.flows || []), ...(storeData.components || [])];
    const tagSet = new Set<string>();
    items.forEach(item => {
      item.tags?.forEach(tag => {
        if (tag.tags_id?.name) {
          tagSet.add(tag.tags_id.name);
        }
      });
    });
    return Array.from(tagSet).sort();
  }, [storeData]);

  // Get unique authors for filter
  const allAuthors = useMemo(() => {
    if (!storeData) return [];
    const items = [...(storeData.flows || []), ...(storeData.components || [])];
    const authorSet = new Set<string>();
    items.forEach(item => {
      authorSet.add(item.author.username);
    });
    return Array.from(authorSet).sort();
  }, [storeData]);

  const handleDownload = (item: StoreItem) => {
    setDownloadingItems(prev => new Set(prev).add(item.id));
    
    // Simple download implementation
    const data = { name: item.name, description: item.description, type: item.type };
    const blob = new Blob([JSON.stringify(data, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${item.name}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    
    setDownloadingItems(prev => {
      const newSet = new Set(prev);
      newSet.delete(item.id);
      return newSet;
    });
  };

  const clearAllFilters = () => {
    setSearchTerm("");
    setSelectedTags([]);
    setAuthorFilter("");
    setShowPrivateOnly(false);
    setCurrentPage(1);
  };

  if (isLoading) {
    return (
      <div className="flex h-full w-full items-center justify-center">
        <div className="text-center">
          <IconComponent name="Loader2" className="mx-auto h-8 w-8 animate-spin mb-4" />
          <p className="text-muted-foreground">{t('common.loading')}</p>
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex h-full w-full items-center justify-center">
        <div className="text-center">
          <IconComponent name="AlertCircle" className="mx-auto h-8 w-8 text-destructive mb-4" />
          <p className="text-muted-foreground">{t('common.error')}</p>
        </div>
      </div>
    );
  }

  return (
    <div className="flex h-full flex-col">
      {/* Header */}
      <div className="border-b bg-background p-6">
        <div className="flex items-center justify-between">
          <div>
            <h1 className="text-3xl font-bold tracking-tight">{t('showcase.title')}</h1>
            <p className="text-muted-foreground mt-2">{t('showcase.description')}</p>
          </div>
        </div>

        {/* Search and Filters */}
        <div className="mt-6 space-y-4">
          {/* Search */}
          <div className="flex gap-4">
            <div className="flex-1">
              <Input
                placeholder={t('common.search')}
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="max-w-md"
              />
            </div>
          </div>

          {/* Filters */}
          <div className="flex flex-wrap gap-2">
            {/* Tags */}
            <div className="flex flex-wrap gap-1">
              {allTags.slice(0, 10).map((tag) => (
                <Badge
                  key={tag}
                  variant={selectedTags.includes(tag) ? "default" : "outline"}
                  className="cursor-pointer hover:bg-primary/10"
                  onClick={() => {
                    setSelectedTags(prev =>
                      prev.includes(tag)
                        ? prev.filter(t => t !== tag)
                        : [...prev, tag]
                    );
                    setCurrentPage(1);
                  }}
                >
                  {tag}
                </Badge>
              ))}
            </div>

            {/* Author Filter */}
            <select
              value={authorFilter}
              onChange={(e) => {
                setAuthorFilter(e.target.value);
                setCurrentPage(1);
              }}
              className="px-3 py-1 border rounded-md text-sm"
            >
              <option value="">{t('showcase.all')} {t('showcase.authors')}</option>
              {allAuthors.map((author) => (
                <option key={author} value={author}>
                  {author}
                </option>
              ))}
            </select>

            {/* Privacy Filter */}
            <Button
              variant={showPrivateOnly ? "default" : "outline"}
              size="sm"
              onClick={() => {
                setShowPrivateOnly(!showPrivateOnly);
                setCurrentPage(1);
              }}
            >
              <IconComponent name="Lock" className="h-4 w-4 mr-2" />
              {t('showcase.privateOnly')}
            </Button>
          </div>
        </div>
      </div>

      {/* Content */}
      <div className="flex-1 overflow-hidden">
        <Tabs value={activeTab} onValueChange={setActiveTab} className="h-full">
          <div className="border-b px-6">
            <TabsList>
              <TabsTrigger value="all">{t('showcase.all')} ({filteredItems.length})</TabsTrigger>
              <TabsTrigger value="flows">{t('showcase.flows')} ({storeData?.flows.length || 0})</TabsTrigger>
              <TabsTrigger value="components">{t('showcase.components')} ({storeData?.components.length || 0})</TabsTrigger>
            </TabsList>
          </div>

          <TabsContent value={activeTab} className="h-full overflow-auto">
            <div className="px-6 py-4 space-y-4">
              {/* Results Info */}
              <div className="flex items-center justify-between">
                <p className="text-sm text-muted-foreground">
                  {t('showcase.showingItems', { count: paginatedItems.length, total: filteredItems.length })}
                  {filteredItems.length !== (storeData?.summary.total_items || 0) &&
                    ` (${t('showcase.filteredFrom', { total: storeData?.summary.total_items || 0 })})`
                  }
                </p>
                {totalPages > 1 && (
                  <div className="flex items-center gap-2">
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => setCurrentPage(prev => Math.max(1, prev - 1))}
                      disabled={currentPage === 1}
                    >
                      {t('showcase.previous')}
                    </Button>
                    <span className="text-sm">
                      {t('showcase.page', { current: currentPage, total: totalPages })}
                    </span>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => setCurrentPage(prev => Math.min(totalPages, prev + 1))}
                      disabled={currentPage === totalPages}
                    >
                      {t('showcase.next')}
                    </Button>
                  </div>
                )}
              </div>

              {/* Items Grid */}
              <div className="grid gap-4 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 2xl:grid-cols-6">
                {paginatedItems.map((item) => (
                  <ShowcaseCard
                    key={item.id}
                    item={item}
                    onDownload={() => handleDownload(item)}
                    isDownloading={downloadingItems.has(item.id)}
                  />
                ))}
              </div>

              {filteredItems.length === 0 && (
                <div className="flex h-64 items-center justify-center text-muted-foreground">
                  <div className="text-center">
                    <IconComponent name="Search" className="mx-auto h-12 w-12 mb-4" />
                    <p>{t('showcase.noItemsFound')}</p>
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={clearAllFilters}
                      className="mt-2"
                    >
                      {t('showcase.clearAllFilters')}
                    </Button>
                  </div>
                </div>
              )}

              {/* Bottom Pagination */}
              {totalPages > 1 && (
                <div className="flex justify-center pt-4">
                  <div className="flex items-center gap-2">
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => setCurrentPage(1)}
                      disabled={currentPage === 1}
                    >
                      {t('showcase.first')}
                    </Button>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => setCurrentPage(prev => Math.max(1, prev - 1))}
                      disabled={currentPage === 1}
                    >
                      {t('showcase.previous')}
                    </Button>
                    <span className="text-sm px-4">
                      {t('showcase.page', { current: currentPage, total: totalPages })}
                    </span>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => setCurrentPage(prev => Math.min(totalPages, prev + 1))}
                      disabled={currentPage === totalPages}
                    >
                      {t('showcase.next')}
                    </Button>
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => setCurrentPage(totalPages)}
                      disabled={currentPage === totalPages}
                    >
                      {t('showcase.last')}
                    </Button>
                  </div>
                </div>
              )}
            </div>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );
}

interface ShowcaseCardProps {
  item: StoreItem;
  onDownload: () => void;
  isDownloading: boolean;
}

function ShowcaseCard({ item, onDownload, isDownloading }: ShowcaseCardProps) {
  const { t } = useTranslation();
  
  const formatDate = (dateString: string) => {
    return new Date(dateString).toLocaleDateString();
  };

  return (
    <Card className="group relative flex h-96 flex-col justify-between overflow-hidden hover:shadow-lg hover:shadow-primary/5 transition-all duration-300 hover:-translate-y-1 border-muted-foreground/20 hover:border-primary/30">
      {/* Header with gradient background */}
      <div className="absolute inset-x-0 top-0 h-1 bg-gradient-to-r from-primary/50 to-primary/20" />

      <CardHeader className="pb-3 space-y-3">
        <div className="flex items-start justify-between gap-2">
          <div className="flex items-center gap-2">
            <div className={cn(
              "p-2 rounded-lg",
              item.type === "COMPONENT"
                ? "bg-component-icon/10 text-component-icon"
                : "bg-flow-icon/10 text-flow-icon"
            )}>
              <IconComponent
                name={item.type === "COMPONENT" ? "ToyBrick" : "Group"}
                className="h-4 w-4"
              />
            </div>
            <Badge
              variant={item.type === "COMPONENT" ? "default" : "secondary"}
              className="text-xs font-medium"
            >
              {item.type}
            </Badge>
          </div>
          <div className="flex items-center gap-1">
            {item.technical?.private && (
              <ShadTooltip content={t('showcase.privateComponent')}>
                <IconComponent name="Lock" className="h-4 w-4 text-amber-500" />
              </ShadTooltip>
            )}
            {item.stats.likes > 10 && (
              <ShadTooltip content={t('showcase.popularComponent')}>
                <IconComponent name="Star" className="h-4 w-4 text-yellow-500" />
              </ShadTooltip>
            )}
          </div>
        </div>

        <div className="space-y-2">
          <CardTitle className="text-lg leading-tight font-semibold">
            <ShadTooltip content={item.name}>
              <div className="truncate group-hover:text-primary transition-colors">
                {item.name}
              </div>
            </ShadTooltip>
          </CardTitle>

          <CardDescription className="line-clamp-3 text-sm leading-relaxed">
            {item.description}
          </CardDescription>
        </div>
      </CardHeader>

      <CardContent className="flex-1 pb-3 space-y-4">
        {/* Stats Row */}
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-4 text-xs">
            <ShadTooltip content={`${item.stats.downloads} ${t('showcase.downloads')}`}>
              <div className="flex items-center gap-1 px-2 py-1 bg-muted/50 rounded-md">
                <IconComponent name="Download" className="h-3 w-3 text-blue-500" />
                <span className="font-medium">{item.stats.downloads}</span>
              </div>
            </ShadTooltip>
            <ShadTooltip content={`${item.stats.likes} ${t('showcase.likes')}`}>
              <div className="flex items-center gap-1 px-2 py-1 bg-muted/50 rounded-md">
                <IconComponent name="Heart" className="h-3 w-3 text-red-500" />
                <span className="font-medium">{item.stats.likes}</span>
              </div>
            </ShadTooltip>
          </div>
          <div className="text-xs text-muted-foreground">
            {item.technical?.last_tested_version && (
              <span className="px-2 py-1 bg-green-500/10 text-green-700 dark:text-green-400 rounded-md">
                v{item.technical.last_tested_version}
              </span>
            )}
          </div>
        </div>

        {/* Author & Date Info */}
        <div className="space-y-1 text-xs text-muted-foreground">
          <div className="flex items-center gap-1">
            <IconComponent name="User" className="h-3 w-3" />
            <span>{t('showcase.by')}</span>
            <span className="font-medium text-foreground">{item.author.username}</span>
          </div>
          <div className="flex items-center gap-1">
            <IconComponent name="Calendar" className="h-3 w-3" />
            <span>{t('showcase.updated')} {formatDate(item.dates.updated)}</span>
          </div>
        </div>

        {/* Tags */}
        {item.tags && Array.isArray(item.tags) && item.tags.length > 0 && (
          <div className="space-y-1">
            <div className="flex flex-wrap gap-1">
              {item.tags.slice(0, 3).map((tag, index) =>
                tag?.tags_id?.name ? (
                  <Badge
                    key={tag.tags_id.id || `tag-${index}`}
                    variant="outline"
                    className="text-xs px-2 py-0.5 hover:bg-primary/10 transition-colors"
                  >
                    {tag.tags_id.name}
                  </Badge>
                ) : null
              )}
              {item.tags.length > 3 && (
                <ShadTooltip content={t('showcase.moreTags', { 
                  count: item.tags.length - 3, 
                  tags: item.tags.slice(3).filter(t => t?.tags_id?.name).map(t => t.tags_id?.name || '').join(', ') 
                })}>
                  <Badge variant="outline" className="text-xs px-2 py-0.5">
                    +{item.tags.length - 3}
                  </Badge>
                </ShadTooltip>
              )}
            </div>
          </div>
        )}
      </CardContent>

      <CardFooter className="pt-3 pb-4">
        <Button
          onClick={onDownload}
          disabled={isDownloading}
          className="w-full group/btn hover:shadow-md transition-all duration-200 bg-gradient-to-r from-primary to-primary/90 hover:from-primary/90 hover:to-primary"
          size="sm"
        >
          {isDownloading ? (
            <>
              <IconComponent name="Loader2" className="mr-2 h-4 w-4 animate-spin" />
              <span>{t('showcase.downloading')}</span>
            </>
          ) : (
            <>
              <IconComponent name="Download" className="mr-2 h-4 w-4 group-hover/btn:animate-bounce" />
              <span>{t('showcase.downloadJson')}</span>
              <IconComponent name="ExternalLink" className="ml-2 h-3 w-3 opacity-0 group-hover/btn:opacity-100 transition-opacity" />
            </>
          )}
        </Button>
      </CardFooter>
    </Card>
  );
}
