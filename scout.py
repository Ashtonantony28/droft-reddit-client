import praw
import os
import argparse
from dotenv import load_dotenv

load_dotenv()

reddit = praw.Reddit(
    client_id=os.getenv("REDDIT_CLIENT_ID"),
    client_secret=os.getenv("REDDIT_CLIENT_SECRET"),
    user_agent=os.getenv("REDDIT_USER_AGENT", "DroftStudio/0.1"),
    # Read-only mode — no username or password
)

PAIN_KEYWORDS = [
    "i wish there was",
    "is there a tool",
    "anyone know a tool",
    "alternative to",
    "frustrated with",
    "pain point",
    "problem with",
    "does anyone else",
    "struggling with",
]


def fetch_posts(subreddit_name: str, limit: int = 100, sort: str = "new"):
    """Fetch recent posts from a subreddit. Read-only."""
    subreddit = reddit.subreddit(subreddit_name)

    if sort == "new":
        posts = subreddit.new(limit=limit)
    elif sort == "hot":
        posts = subreddit.hot(limit=limit)
    elif sort == "top":
        posts = subreddit.top(limit=limit, time_filter="week")
    else:
        posts = subreddit.new(limit=limit)

    results = []
    for post in posts:
        text = f"{post.title} {post.selftext}".lower()
        if any(kw in text for kw in PAIN_KEYWORDS):
            results.append({
                "title": post.title,
                "url": f"https://reddit.com{post.permalink}",
                "score": post.score,
                "text_preview": post.selftext[:300] if post.selftext else "",
            })

    return results


def fetch_search(subreddit_name: str, query: str, limit: int = 50):
    """Search for specific terms in a subreddit. Read-only."""
    subreddit = reddit.subreddit(subreddit_name)
    results = []

    for post in subreddit.search(query, limit=limit, sort="new"):
        results.append({
            "title": post.title,
            "url": f"https://reddit.com{post.permalink}",
            "score": post.score,
            "text_preview": post.selftext[:300] if post.selftext else "",
        })

    return results


def print_results(results: list, source: str):
    print(f"\n=== {source} — {len(results)} results ===\n")
    for i, r in enumerate(results, 1):
        print(f"{i}. {r['title']}")
        print(f"   {r['url']}")
        if r["text_preview"]:
            print(f"   {r['text_preview'][:150]}...")
        print()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Read-only Reddit market research scout")
    parser.add_argument("--subreddit", default="SaaS", help="Subreddit to scan")
    parser.add_argument("--limit", type=int, default=100, help="Number of posts to fetch")
    parser.add_argument("--query", default=None, help="Optional search query")
    parser.add_argument("--sort", default="new", choices=["new", "hot", "top"])
    args = parser.parse_args()

    if args.query:
        results = fetch_search(args.subreddit, args.query, args.limit)
        print_results(results, f"r/{args.subreddit} — search: '{args.query}'")
    else:
        results = fetch_posts(args.subreddit, args.limit, args.sort)
        print_results(results, f"r/{args.subreddit} — {args.sort}")
