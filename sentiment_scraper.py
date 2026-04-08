import os
from dotenv import load_dotenv
from apify_client import ApifyClient

# Load the secret keys from the .env file
load_dotenv()

def scrape_youtube_sentiment(search_query="Nifty 50 analysis today", max_videos=2):
    """
    Commands Apify to search YouTube and grab video details/transcripts.
    """
    print(f"🕵️‍♂️ Deploying Apify scraper for: '{search_query}'...")
    
    apify_token = os.getenv("APIFY_API_TOKEN")
    if not apify_token:
        raise ValueError("Apify token not found! Did you create the .env file?")
        
    client = ApifyClient(apify_token)

    # UPDATED: Using the current, most reliable YouTube scraper on Apify
    actor_id = "streamers/youtube-scraper"
    
    run_input = {
        "searchQueries": [search_query], 
        "maxResults": max_videos,        
    }

    try:
        print(f"Running Apify Actor ({actor_id}). This usually takes 30-60 seconds...")
        
        # Start the scraper and wait for it to finish
        run = client.actor(actor_id).call(run_input=run_input)
        
        print("Scraping complete. Fetching data from Apify cloud...")
        dataset_items = client.dataset(run["defaultDatasetId"]).list_items().items
        
        extracted_data = []
        for item in dataset_items:
            video_info = {
                "channel": item.get("channelName", "Unknown"),
                "title": item.get("title", ""),
                "url": item.get("url", ""),
                # Grabbing the text description. The new actor uses 'description' or 'text'
                "text_content": item.get("description", item.get("text", ""))[:500] 
            }
            extracted_data.append(video_info)
            
        return extracted_data

    except Exception as e:
        print(f"❌ Error during scraping: {e}")
        return None

# Test the function if we run this file directly
if __name__ == "__main__":
    results = scrape_youtube_sentiment(search_query="Reliance share latest news", max_videos=2)
    
    print("\n--- SCRAPE RESULTS ---")
    if results:
        for i, res in enumerate(results):
            print(f"\nVideo {i+1}:")
            print(f"Channel: {res['channel']}")
            print(f"Title: {res['title']}")
            print(f"Content Snippet: {res['text_content'][:100]}...")
    else:
        print("No results found.")