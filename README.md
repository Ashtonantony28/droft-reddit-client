# droft-reddit-client

A lightweight, read-only Reddit API client used by Droft Studio for market research.

## What it does

Fetches public posts and comments from specified subreddits to identify recurring pain points and unmet needs across niche communities. All data collected is already publicly visible on Reddit without authentication.

## What it does NOT do

- Does not post, comment, or vote
- Does not send messages to users
- Does not scrape user profiles or personal data
- Does not store or sell any Reddit data
- Does not interact with Reddit in any way beyond read-only GET requests

## Usage

```bash
pip install praw python-dotenv
python scout.py --subreddit SaaS --limit 100
```

## Environment variables

```
REDDIT_CLIENT_ID=your_client_id
REDDIT_CLIENT_SECRET=your_client_secret
REDDIT_USER_AGENT=DroftStudio/0.1 by u/your_username
```

## Subreddits used

Read-only access to public posts in: r/SaaS, r/Entrepreneur, r/IndieHackers, r/sideproject, r/microsaas, r/smallbusiness, r/webdev, r/freelance, r/digitalmarketing, r/productivity

## License

MIT

