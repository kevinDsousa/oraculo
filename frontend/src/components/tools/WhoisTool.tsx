import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";

export function WhoisTool() {
  const [domain, setDomain] = useState("");
  const [result, setResult] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSearch = async () => {
    if (!domain) {
      setError("Please enter a domain to search.");
      return;
    }
    setIsLoading(true);
    setError("");
    setResult("");

    try {
            const response = await fetch(`/api/v1/tools/whois/${domain}`);
      const text = await response.text();

      if (!response.ok) {
        // FastAPI HTTPException detail is in the response body
        const errorData = JSON.parse(text); // Try to parse error detail
        throw new Error(errorData.detail || "An error occurred.");
      }

      setResult(text);
    } catch (e: any) {
      setError(e.message || "Failed to fetch WHOIS data.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardHeader>
        <CardTitle>WHOIS Lookup</CardTitle>
        <CardDescription>Enter a domain to get its WHOIS registration data.</CardDescription>
      </CardHeader>
      <CardContent>
        <div className="flex w-full items-center space-x-2">
          <Input
            type="text"
            placeholder="example.com"
            value={domain}
            onChange={(e) => setDomain(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
            disabled={isLoading}
          />
          <Button onClick={handleSearch} disabled={isLoading}>
            {isLoading ? "Searching..." : "Search"}
          </Button>
        </div>
        {error && <p className="text-red-500 text-sm mt-4">{error}</p>}
      </CardContent>
      {result && (
        <CardFooter>
          <pre className="w-full bg-slate-900 text-slate-100 p-4 rounded-md text-sm overflow-x-auto">
            {result}
          </pre>
        </CardFooter>
      )}
    </Card>
  );
}
