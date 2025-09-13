import { useState } from "react";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle } from "@/components/ui/card";

interface SherlockResult {
  [site: string]: {
    url_main: string;
    url_user: string;
    status: string;
    http_status: number;
    response_time_s: number;
  };
}

export function SherlockTool() {
  const [username, setUsername] = useState("");
  const [results, setResults] = useState<SherlockResult>({});
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");

  const foundProfiles = Object.values(results).filter(r => r.status === 'CLAIMED');

  const handleSearch = async () => {
    if (!username) {
      setError("Please enter a username to search.");
      return;
    }
    setIsLoading(true);
    setError("");
    setResults({});

    try {
      const response = await fetch(`/api/v1/tools/username/${username}`);
      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "An error occurred.");
      }

      setResults(data);
    } catch (e: any) {
      setError(e.message || "Failed to fetch Sherlock data.");
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Card className="w-full max-w-2xl mx-auto">
      <CardHeader>
        <CardTitle>Sherlock Username Search</CardTitle>
        <CardDescription>Search for a username across hundreds of social networks.</CardDescription>
      </CardHeader>
      <CardContent>
        <div className="flex w-full items-center space-x-2">
          <Input
            type="text"
            placeholder="yourusername"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
            disabled={isLoading}
          />
          <Button onClick={handleSearch} disabled={isLoading}>
            {isLoading ? "Searching..." : "Search"}
          </Button>
        </div>
        {error && <p className="text-red-500 text-sm mt-4">{error}</p>}
      </CardContent>
      {foundProfiles.length > 0 && (
        <CardFooter className="flex-col items-start">
            <h3 className="font-bold mb-2">Found Profiles:</h3>
            <ul className="list-disc pl-5 space-y-1">
                {foundProfiles.map(result => (
                    <li key={result.url_main}>
                        <a href={result.url_user} target="_blank" rel="noopener noreferrer" className="text-blue-400 hover:underline">
                            {result.url_main}
                        </a>
                    </li>
                ))}
            </ul>
        </CardFooter>
      )}
    </Card>
  );
}
