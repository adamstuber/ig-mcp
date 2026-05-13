"""Quick test to call the Instagram API directly."""
import asyncio
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

async def main():
    from src.instagram_client import InstagramClient

    from src.config import reload_settings
    reload_settings()

    def safe(s):
        return str(s).encode("ascii", "replace").decode("ascii")

    async with InstagramClient() as client:
        print("=== get_profile_info ===")
        try:
            profile = await client.get_profile_info()
            print(f"  username:   {profile.username}")
            print(f"  name:       {safe(profile.name)}")
            print(f"  bio:        {safe(profile.biography)}")
            print(f"  followers:  {profile.followers_count}")
            print(f"  following:  {profile.follows_count}")
            print(f"  posts:      {profile.media_count}")
            print(f"  website:    {profile.website}")
            print("  SUCCESS")
        except Exception as e:
            print(f"  FAILED: {e}")

        print("\n=== get_media_posts (limit=3) ===")
        try:
            posts = await client.get_media_posts(limit=3)
            for p in posts:
                caption_preview = safe((p.caption or "")[:60].replace("\n", " "))
                print(f"  [{p.media_type}] {p.id} | likes={p.like_count} comments={p.comments_count} | {caption_preview}")
            print("  SUCCESS")
        except Exception as e:
            print(f"  FAILED: {e}")

        print("\n=== get_account_insights ===")
        try:
            insights = await client.get_account_insights()
            for i in insights:
                # API now returns total_value format instead of values list
                val = (i.total_value or {}).get("value", "N/A")
                print(f"  {i.name}: {val}")
            print("  SUCCESS")
        except Exception as e:
            print(f"  FAILED: {e}")

        print("\n=== get_media_insights (first post) ===")
        try:
            posts = await client.get_media_posts(limit=1)
            if posts:
                media_id = posts[0].id
                print(f"  media_id: {media_id}")
                insights = await client.get_media_insights(media_id)
                for i in insights:
                    print(f"  {i.name}: {i.values}")
                print("  SUCCESS")
        except Exception as e:
            print(f"  FAILED: {e}")

asyncio.run(main())
