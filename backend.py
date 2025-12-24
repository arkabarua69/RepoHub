import requests
from difflib import get_close_matches

# --- Advanced Keyword List for Robust Autocorrect ---
# Expanded list of common frameworks, languages, and tools for better typo matching
COMMON_KEYWORDS = [
    "bootstrap",
    "django",
    "flask",
    "react",
    "vue",
    "angular",
    "python",
    "javascript",
    "typescript",
    "java",
    "csharp",
    "golang",
    "ruby",
    "swift",
    "kotlin",
    "php",
    "rust",
    "cpp",
    "c",
    "html",
    "css",
    "tailwind",
    "sass",
    "less",
    "webpack",
    "babel",
    "nodejs",
    "npm",
    "docker",
    "kubernetes",
    "aws",
    "azure",
    "gcp",
    "sqlite",
    "postgresql",
    "mongodb",
    "redis",
    "tensorflow",
    "pytorch",
    "scikit-learn",
    "numpy",
    "pandas",
    "rstats",
    "flutter",
    "xamarin",
    "electron",
    "nextjs",
    "nuxtjs",
    "svelte",
    "jquery",
    "express",
    "spring",
    "rails",
    "laravel",
    "graphql",
    "rest",
    "api",
    "testing",
    "pytest",
    "jest",
    "cypress",
    "machinelearning",
    "ai",
    "webdev",
    "security",
    "linux",
    "windows",
    "macos",
    "blockchain",
    "game",
    "graphics",
    "cli",
    "shell",
    "bash",
    "frontend",
    "backend",
    "fullstack",
    "devops",
    "microservices",
    "tkinter",
]


def correct_search(query):
    """
    Auto-corrects the search query using fuzzy matching against a large
    list of common development keywords.

    Returns: (corrected_query: str, original_query: str, was_corrected: bool)
    """
    original_query = query.strip()
    words = original_query.lower().split()
    corrected_words = []
    correction_made = False

    for w in words:
        # Look for the closest match with a cutoff of 0.7 (70% similarity)
        match = get_close_matches(w, COMMON_KEYWORDS, n=1, cutoff=0.7)

        if match and match[0] != w:
            # If a match is found AND it's different from the original word
            corrected_words.append(match[0])
            correction_made = True
        else:
            # No correction needed for this word
            corrected_words.append(w)

    corrected_query = " ".join(corrected_words)
    return corrected_query, original_query, correction_made


def search_github(query, per_page=20):
    """
    Searches GitHub for repositories, applying autocorrection first.

    Returns:
        tuple: (results: list, corrected_query: str, original_query: str)
        Returns an empty list for results if an error occurs.
    """

    # Apply autocorrection logic
    corrected_query, original_query, correction_made = correct_search(query)

    # Use the corrected query for the API call
    search_term = corrected_query

    url = f"https://api.github.com/search/repositories?q={search_term}&sort=stars&order=desc&per_page={per_page}"

    # In a real-world app, you would use authentication headers (e.g., Personal Access Token)
    # to avoid hitting rate limits quickly.
    headers = {"Accept": "application/vnd.github.v3+json"}

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()  # Raise an exception for bad status codes (4xx or 5xx)

        data = response.json()

        if "items" not in data:
            # This handles cases where the API returns a success status but not the expected 'items' key
            return ([], corrected_query, original_query)

        results = []
        for repo in data["items"]:
            results.append(
                {
                    "name": repo["name"],
                    "author": repo["owner"]["login"],
                    "link": repo["html_url"],
                    "stars": repo["stargazers_count"],
                    "description": (
                        repo["description"]
                        if repo["description"]
                        else "No description provided."
                    ),
                }
            )

        # Return the list of results and the correction metadata
        return (results, corrected_query, original_query)

    except requests.exceptions.RequestException as e:
        # Log the specific error (e.g., connection error, timeout, bad status code)
        print(f"GitHub API Request Error: {e}")
        # Return empty results upon failure
        return ([], corrected_query, original_query)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return ([], corrected_query, original_query)
