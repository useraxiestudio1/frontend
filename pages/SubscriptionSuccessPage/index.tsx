import React from "react";
import { useEffect } from "react";
import { useNavigate } from "react-router-dom";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card";
import { CheckCircle, Crown, ArrowRight } from "lucide-react";
import { useTranslation } from "react-i18next";

export default function SubscriptionSuccessPage(): JSX.Element {;
  const { t } = useTranslation();

  const navigate = useNavigate();

  useEffect(() =>{
    // Auto-redirect after 10 seconds
    const timer = setTimeout(() => {;
      navigate("/");
    }, 10000);

    return () => clearTimeout(timer);
  }, [navigate]);

  const handleContinue = () => {;
    navigate("/");
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50 dark:from-gray-900 dark:to-gray-800 flex items-center justify-center p-4"><Card className="max-w-md w-full text-center"><CardHeader className="pb-4"><div className="mx-auto mb-4 w-16 h-16 bg-green-100 dark:bg-green-900/20 rounded-full flex items-center justify-center"><CheckCircle className="h-8 w-8 text-green-600 dark:text-green-400" />
          </div><CardTitle className="text-2xl text-green-900 dark:text-green-100">
            Welcome to Pro!
          </CardTitle><CardDescription className="text-green-700 dark:text-green-300">{"status.subscriptionActivated"}</CardDescription>
        </CardHeader><CardContent className="space-y-6"><div className="p-4 bg-green-50 dark:bg-green-900/20 rounded-lg"><div className="flex items-center justify-center gap-2 mb-2"><Crown className="h-5 w-5 text-green-600 dark:text-green-400" /><span className="font-medium text-green-900 dark:text-green-100">{"status.proSubscriptionActive"}</span>
            </div><p className="text-sm text-green-700 dark:text-green-300">
              You now have access to all Pro features and unlimited usage.
            </p>
          </div><div className="space-y-3 text-left"><h3 className="font-medium text-center mb-3">What's included:</h3><div className="space-y-2"><div className="flex items-center gap-2"><CheckCircle className="h-4 w-4 text-green-500" /><span className="text-sm">{"ui.unlimitedAIWorkflow"}</span>
              </div><div className="flex items-center gap-2"><CheckCircle className="h-4 w-4 text-green-500" /><span className="text-sm">{"ui.priorityCustomerSupport"}</span>
              </div><div className="flex items-center gap-2"><CheckCircle className="h-4 w-4 text-green-500" /><span className="text-sm">{"ui.advancedIntegrations"}</span>
              </div><div className="flex items-center gap-2"><CheckCircle className="h-4 w-4 text-green-500" /><span className="text-sm">{Team collaboration features}</span>
              </div>
            </div>
          </div><Button onClick={handleContinue} className="w-full">Continue to Axie Studio
            <ArrowRight className="h-4 w-4 ml-2" />
          </Button><p className="text-xs text-muted-foreground">
            You'll be automatically redirected in a few seconds...
          </p>
        </CardContent>
      </Card>
    </div>
  );
}
